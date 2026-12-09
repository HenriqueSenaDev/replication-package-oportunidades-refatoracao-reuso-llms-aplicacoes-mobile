"""Compare local SonarQube and CodeQL observations for a configured RQ3 cohort."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path

import tree_sitter_java
import tree_sitter_kotlin
from tree_sitter import Language, Parser

from configuracao_rq3 import CLAUDE, RAIZ, ler_configuracao

TYPE_NODES = {
    "class_declaration", "interface_declaration", "record_declaration", "enum_declaration",
    "annotation_type_declaration", "object_declaration", "companion_object", "object_literal",
    "type_parameter", "enum_entry",
}
FUNCTIONAL_NODES = {"lambda_expression", "lambda_literal", "method_reference", "callable_reference"}
PARSERS = {
    ".java": Parser(Language(tree_sitter_java.language())),
    ".kt": Parser(Language(tree_sitter_kotlin.language())),
}
METRICS = ("acoplamento_total", "acoplamento_codigo_fonte")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows, fields=None):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or (list(rows[0]) if rows else []))
        writer.writeheader()
        writer.writerows(rows)


def direction(delta):
    if delta is None:
        return ""
    return "aumento" if delta > 0 else "redução" if delta < 0 else "manutenção"


def measure(row, metric):
    if row is None or row[metric] == "":
        return None
    return int(row[metric])


def delta(before, after):
    return after - before if before is not None and after is not None else None


def group(rows, key):
    buckets = defaultdict(list)
    for row in rows:
        buckets[key(row)].append(row)
    return buckets


def sonar_files(project, data, before_rows, after_rows):
    indexes = [group(rows, lambda row: row["path"]) for rows in (before_rows, after_rows)]
    output = []
    for file in data["files"]:
        paths = (file["old"], file["new"])
        found = [index.get(path, []) for index, path in zip(indexes, paths)]
        values = [measure(rows[0], "complexity") if len(rows) == 1 else None for rows in found]
        variation = delta(*values)
        if None in paths:
            status = "arquivo adicionado" if paths[0] is None else "arquivo removido"
        elif any(len(rows) > 1 for rows in found):
            status = "medição ambígua"
        elif variation is None:
            status = "sem cobertura em ambas as versões" if values == [None, None] else (
                "sem cobertura antes" if values[0] is None else "sem cobertura depois")
        else:
            status = "comparável"
        output.append(dict(
            projeto=project, status_git=file["status"], arquivo_antes=paths[0], arquivo_depois=paths[1],
            linguagem="Java" if (paths[1] or paths[0]).endswith(".java") else "Kotlin",
            status=status, complexidade_antes=values[0], complexidade_depois=values[1],
            delta_complexidade=variation, magnitude_complexidade=abs(variation) if variation is not None else None,
            direção=direction(variation),
        ))
    return output


def type_node(node):
    return node.type in TYPE_NODES or (
        node.type == "object_creation_expression" and any(child.type == "class_body" for child in node.children)
    )


def tokens(node, root, identifier=None):
    """Fingerprint a declaration without comments or the bodies of nested types."""
    if "comment" in node.type or node.is_missing:
        return ()
    if node != root and type_node(node) and node.type != "type_parameter":
        return ()
    if node == identifier:
        return (b"<nome>",)
    if not node.children:
        return (node.text,) if node.text.strip() else ()
    return tuple(token for child in node.children for token in tokens(child, root, identifier))


@dataclass(frozen=True)
class Declaration:
    kind: str
    name: str
    line: int
    end: int
    anchor: int
    body: tuple[bytes, ...]
    masked: tuple[bytes, ...]


def declarations(path, source):
    root = PARSERS[Path(path).suffix].parse(source.encode("utf-8")).root_node
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        stack.extend(reversed(node.named_children))
        if not type_node(node) and node.type not in FUNCTIONAL_NODES:
            continue
        name = node.child_by_field_name("name")
        if name is None and node.type in {"type_parameter", "enum_entry", "companion_object"}:
            name = next((child for child in node.named_children if child.type in {"identifier", "type_identifier"}), None)
        label = name.text.decode("utf-8") if name else {
            "companion_object": "Companion", "object_literal": "<anonymous class>",
            "object_creation_expression": "<anonymous class>",
        }.get(node.type)
        if node.type in FUNCTIONAL_NODES:
            label = "<anonymous class>"
        if label is None:
            continue
        result.append(Declaration(
            node.type, label, node.start_point.row + 1, node.end_point.row + 1,
            (name or node).start_point.row + 1, tokens(node, node), tokens(node, node, name),
        ))
    if path.endswith(".kt"):
        members = [node for node in root.named_children
                   if node.type in {"function_declaration", "property_declaration", "type_alias"}]
        body = tuple(token for member in members for token in tokens(member, member))
        if body:
            result.append(Declaration("facade", Path(path).stem + "Kt", 0, 0, 0, body, body))
    return result


@dataclass(frozen=True)
class Observation:
    path: str
    name: str
    line: int
    values: tuple[int | None, int | None]
    decl: Declaration | None


def observations(rows, sources):
    decls = {path: declarations(path, source) for path, source in sources.items()}
    result = []
    for row in rows:
        path = row["arquivo"]
        if path not in sources:
            continue
        name = row["nome_tipo"]
        simple = name.rsplit(".", 1)[-1].rsplit("$", 1)[-1]
        line = int(row["linha"])
        candidates = [d for d in decls[path] if d.name == simple and d.line <= line <= d.end
                      and (d.kind not in FUNCTIONAL_NODES or d.line == line)]
        anchors = [d for d in candidates if line in {d.line, d.anchor}]
        candidates = anchors or candidates
        result.append(Observation(
            path, name, line, tuple(measure(row, m) for m in METRICS),
            candidates[0] if len(candidates) == 1 else None,
        ))
    named_types = TYPE_NODES - {"type_parameter", "object_literal", "enum_entry"}
    linked = {(row.path, row.decl) for row in result}
    unlinked = [
        (path, declaration) for path, entries in decls.items() for declaration in entries
        if declaration.kind in named_types and (path, declaration) not in linked
    ]
    return result, unlinked


def line_correspondence(old, new):
    blocks = SequenceMatcher(None, old.splitlines(), new.splitlines(), autojunk=False).get_matching_blocks()
    return {a + offset + 1: b + offset + 1 for a, b, size in blocks for offset in range(size)}


def pair_types(old, new, path_map, line_maps):
    """Accept only mutually unique pairs at each evidence level."""
    matched = []
    ambiguous = (defaultdict(set), defaultdict(set))
    remaining = [set(range(len(old))), set(range(len(new)))]
    shared_names = [Counter(row.name for row in side) for side in (old, new)]

    def local(a, b):
        return path_map.get(a.path) == b.path

    def compatible(a, b):
        return a.decl is not None and b.decl is not None and a.decl.kind == b.decl.kind

    def anchor(a, b):
        if not local(a, b):
            return False
        lines = line_maps[a.path]
        return lines.get(a.line) == b.line or lines.get(a.decl.anchor) == b.decl.anchor

    rules = (
        ("nome e âncora Git", lambda a, b: a.name == b.name and anchor(a, b)),
        ("nome único no arquivo", lambda a, b: a.name == b.name and local(a, b) and not a.name.startswith("<")
         and local_name_counts[0][a.path, a.name] == local_name_counts[1][b.path, b.name] == 1),
        ("declaração idêntica no arquivo", lambda a, b: local(a, b) and a.name == b.name
         and bool(a.decl.body) and a.decl.body == b.decl.body),
        ("nome e declaração entre arquivos", lambda a, b: a.name == b.name
         and not a.name.startswith("<") and shared_names[0][a.name] == shared_names[1][b.name] == 1
         and a.decl.body == b.decl.body),
        ("declaração idêntica exceto identificador", lambda a, b: a.name != b.name and a.decl.kind not in {"facade", "type_parameter"}
         and min(len(a.decl.masked), len(b.decl.masked)) >= 12 and a.decl.masked == b.decl.masked),
    )
    local_name_counts = [Counter((row.path, row.name) for row in side) for side in (old, new)]
    for label, rule in rules:
        forward, reverse = defaultdict(list), defaultdict(list)
        for i in sorted(remaining[0]):
            for j in sorted(remaining[1]):
                if compatible(old[i], new[j]) and rule(old[i], new[j]):
                    forward[i].append(j)
                    reverse[j].append(i)
        for i, candidates in forward.items():
            if len(candidates) == 1 and len(reverse[candidates[0]]) == 1:
                j = candidates[0]
                matched.append((i, j, label))
                remaining[0].remove(i)
                remaining[1].remove(j)
            else:
                ambiguous[0][i].update(candidates)
                for j in candidates:
                    ambiguous[1][j].add(i)
    return matched, remaining, ambiguous


def codeql_types(project, data, before_rows, after_rows):
    files = data["files"]
    source_indexes = [
        {file[side]: file[f"{side}_text"] for file in files if file[side]} for side in ("old", "new")
    ]
    (old, missing_old), (new, missing_new) = [
        observations(rows, sources) for rows, sources in zip((before_rows, after_rows), source_indexes)
    ]
    path_map = {file["old"]: file["new"] for file in files if file["old"] and file["new"]}
    line_maps = {file["old"]: line_correspondence(file["old_text"], file["new_text"])
                 for file in files if file["old"] in path_map}
    matched, remaining, ambiguous = pair_types(old, new, path_map, line_maps)

    def make_row(a, b, status, evidence, change="", candidates=""):
        result = {"projeto": project, "status": status, "alteração": change, "evidência": evidence,
                  "candidatos": candidates}
        for suffix, observation in (("antes", a), ("depois", b)):
            for label, value in (("arquivo", observation.path if observation else ""),
                                 ("tipo", observation.name if observation else ""),
                                 ("linha", observation.line if observation else ""),
                                 ("declaração", observation.decl.kind if observation and observation.decl else "")):
                result[f"{label}_{suffix}"] = value
        for i, metric in enumerate(METRICS):
            x, y = a.values[i] if a else None, b.values[i] if b else None
            value = delta(x, y) if status == "tipo alterado comparável" else None
            result.update({f"{metric}_antes": x, f"{metric}_depois": y, f"delta_{metric}": value,
                           f"direção_{metric}": direction(value)})
        return result

    output = []
    for i, j, rule in matched:
        a, b = old[i], new[j]
        changes = []
        if a.decl.body != b.decl.body:
            changes.append("declaração")
        if a.path != b.path:
            changes.append("movido")
        if a.name != b.name:
            changes.append("renomeado")
        status = "tipo alterado comparável" if changes else "declaração preservada"
        output.append(make_row(a, b, status, rule, "+".join(changes)))

    for side, rows, other in ((0, old, new), (1, new, old)):
        for i in sorted(remaining[side]):
            row = rows[i]
            candidates = set(ambiguous[side][i]) & remaining[1 - side]
            same_name = [j for j in remaining[1 - side] if row.name == other[j].name and
                         (not row.name.startswith("<") or
                          (path_map.get(row.path) == other[j].path if side == 0 else path_map.get(other[j].path) == row.path))]
            candidates.update(same_name)
            if row.decl is None:
                status = "declaração sem âncora sintática"
            elif candidates:
                status = "correspondência ambígua"
            else:
                status = "sem par confiável antes" if side else "sem par confiável depois"
            label = "; ".join(f"{other[j].path}:{other[j].line} {other[j].name}" for j in sorted(candidates))
            output.append(make_row(None if side else row, row if side else None, status, "", candidates=label))

    coverage = []
    file_indexes = [group(rows, lambda row: row.path) for rows in (old, new)]
    for file in files:
        a, b = [len(index.get(file[side], [])) if file[side] else None
                for side, index in zip(("old", "new"), file_indexes)]
        coverage.append(dict(projeto=project, arquivo_antes=file["old"], arquivo_depois=file["new"],
                             registros_antes=a, registros_depois=b,
                             status="arquivo novo ou removido" if None in (a, b) else
                             "sem registros CodeQL" if not a or not b else "registros nos dois lados"))
    assert len(old) == len(matched) + len(remaining[0])
    assert len(new) == len(matched) + len(remaining[1])
    missing = [dict(projeto=project, versão=side, arquivo=path, declaração=d.name,
                    espécie=d.kind, linha=d.anchor)
               for side, entries in (("antes", missing_old), ("depois", missing_new)) for path, d in entries]
    groups = []
    for version, observations_in_version, unmatched in (
        ("antes", old, remaining[0]), ("depois", new, remaining[1]),
    ):
        by_key = group(enumerate(observations_in_version), lambda item: (item[1].path, item[1].name))
        for (path, name), entries in sorted(by_key.items()):
            if len(entries) > 1:
                groups.append(dict(projeto=project, versão=version, arquivo=path, tipo=name,
                                   registros=len(entries), sem_par=sum(i in unmatched for i, _ in entries),
                                   linhas="; ".join(str(row.line) for _, row in sorted(entries, key=lambda e: e[1].line))))
    return output, coverage, missing, groups


def summarize(project, metric, rows, field, status):
    matched = [row for row in rows if row["status"] == status]
    changes = [row[field] for row in matched if row[field] is not None]
    return dict(projeto=project, métrica=metric, comparáveis=len(changes),
                aumento=sum(v > 0 for v in changes), redução=sum(v < 0 for v in changes),
                manutenção=sum(v == 0 for v in changes), delta_líquido=sum(changes),
                soma_aumentos=sum(v for v in changes if v > 0) if changes else None,
                soma_reduções=sum(v for v in changes if v < 0) if changes else None,
                soma_magnitudes=sum(map(abs, changes)) if changes else None)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("diffs", type=Path)
    cli.add_argument("saida", type=Path)
    cli.add_argument("--auditoria", type=Path, help="diretório novo para os CSVs de auditoria")
    cli.add_argument("--config", type=Path, default=CLAUDE)
    cli.add_argument("--sem-figuras", action="store_true")
    args = cli.parse_args()
    diff = json.loads(args.diffs.read_text(encoding="utf-8"))
    files, types, coverage, missing, groups, summary = [], [], [], [], [], []
    config = ler_configuracao(args.config)
    hashes = {}
    for project, entry in config["projetos"].items():
        data = diff[project]
        if (data["before"], data["after"], data["parents"]) != (
            entry["antes"], entry["depois"], [entry["antes"]]
        ):
            raise ValueError(f"Diff ou topologia incompatível com a configuração: {project}")
        sonar, codeql = [], []
        for side in ("antes", "depois"):
            paths = {key: RAIZ / path for key, path in entry["entradas"][side].items()}
            metadata = json.loads(paths["sonar_json"].read_text(encoding="utf-8"))["metadata"]
            if (metadata["repositoryCommit"], metadata["analysisStatus"], metadata["variant"]) != (
                entry[side], "SUCCESS", entry["variante_sonar"]
            ):
                raise ValueError(f"Coleta SonarQube incompatível: {paths['sonar_json']}")
            sonar.append([row for row in read_csv(paths["sonar_csv"]) if row["codeSet"] == "production"])
            codeql.append(read_csv(paths["codeql_csv"]))
            for path in paths.values():
                hashes[path.relative_to(RAIZ).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        project_files = sonar_files(project, data, *sonar)
        project_types, project_coverage, project_missing, project_groups = codeql_types(project, data, *codeql)
        files.extend(project_files)
        types.extend(project_types)
        coverage.extend(project_coverage)
        missing.extend(project_missing)
        groups.extend(project_groups)
        summary.append(summarize(project, "complexidade", project_files, "delta_complexidade", "comparável"))
        summary.extend(summarize(project, m, project_types, f"delta_{m}", "tipo alterado comparável") for m in METRICS)
    output = args.saida
    output.mkdir(parents=True, exist_ok=False)
    audit = args.auditoria or output / "auditoria"
    audit.mkdir(parents=True, exist_ok=False)
    write_csv(output / "arquivos.csv", files)
    write_csv(output / "tipos.csv", types)
    write_csv(audit / "cobertura-codeql-por-arquivo.csv", coverage)
    write_csv(audit / "declaracoes-sem-vinculo-codeql.csv", missing,
              ["projeto", "versão", "arquivo", "declaração", "espécie", "linha"])
    write_csv(audit / "agrupamentos-codeql.csv", groups,
              ["projeto", "versão", "arquivo", "tipo", "registros", "sem_par", "linhas"])
    write_csv(output / "resumo.csv", summary)
    statuses = Counter((r["projeto"], "SonarQube", r["status"]) for r in files)
    statuses.update((r["projeto"], "CodeQL", r["status"]) for r in types)
    write_csv(output / "status.csv", [dict(projeto=p, ferramenta=t, status=s, quantidade=n)
                                      for (p, t, s), n in sorted(statuses.items())],
              ["projeto", "ferramenta", "status", "quantidade"])
    with (audit / "proveniencia.json").open("x", encoding="utf-8") as stream:
        json.dump({"configuracao": config, "sha256_entradas": hashes,
                   "sha256_diff": hashlib.sha256(args.diffs.read_bytes()).hexdigest()},
                  stream, ensure_ascii=False, indent=2)
    if not args.sem_figuras:
        from figuras_rq3_claude import desenhar_figuras
        desenhar_figuras(summary, output)


if __name__ == "__main__":
    main()

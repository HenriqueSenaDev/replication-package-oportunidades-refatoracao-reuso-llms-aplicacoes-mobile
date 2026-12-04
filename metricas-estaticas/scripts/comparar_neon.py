#!/usr/bin/env python3
"""Compara métricas estáticas (LOC, SonarQube e CodeQL) entre baseline e neon.

Lê apenas os artefatos já coletados em README.md, resultados/pre-refatoracao/ e
resultados/pos-refatoracao/neon/, realiza conferência por segunda via dos
totais Sonar e CodeQL e grava comparacao-neon.csv e comparacao-neon.md.
"""
from __future__ import annotations

import csv
import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRE_DIR = ROOT / "resultados" / "pre-refatoracao" / "metricas-estaticas"
NEON_DIR = ROOT / "resultados" / "pos-refatoracao" / "neon"
OUT_DIR = NEON_DIR / "comparacao"


@dataclass(frozen=True)
class ProjectSpec:
    name: str
    slug: str
    loc_name: str
    loc_file: str
    pre_codeql_csv: Path
    neon_codeql_csv: Path
    pre_sonar_prefix: Path
    neon_sonar_prefix: Path
    codeql_variant: str
    codeql_note: str = ""


PROJECTS = (
    ProjectSpec(
        name="AntennaPod",
        slug="antennapod",
        loc_name="AntennaPod",
        loc_file="loc-antennapod.csv",
        pre_codeql_csv=PRE_DIR / "code-ql/antennapod/antennapod-acoplamento-relativo.csv",
        neon_codeql_csv=NEON_DIR / "metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento-relativo.csv",
        pre_sonar_prefix=PRE_DIR / "sonar-qube/antennapod/antennapod-master-playdebug",
        neon_sonar_prefix=NEON_DIR / "metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon",
        codeql_variant="playDebug",
    ),
    ProjectSpec(
        name="SeriesGuide",
        slug="seriesguide",
        loc_name="SeriesGuide",
        loc_file="loc-seriesguide.csv",
        pre_codeql_csv=PRE_DIR / "code-ql/seriesguide/seriesguide-main-puredebug-com-testes-acoplamento-relativo.csv",
        neon_codeql_csv=NEON_DIR / "metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento-relativo.csv",
        pre_sonar_prefix=PRE_DIR / "sonar-qube/seriesguide/seriesguide-main-puredebug",
        neon_sonar_prefix=NEON_DIR / "metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon",
        codeql_variant="pureDebug",
    ),
    ProjectSpec(
        name="Nextcloud Android",
        slug="nextcloud",
        loc_name="nextcloud-android",
        loc_file="loc-nextcloud.csv",
        pre_codeql_csv=PRE_DIR / "code-ql/nextcloud/nextcloud-master-genericdebug-com-testes-v3-acoplamento-relativo.csv",
        neon_codeql_csv=NEON_DIR / "metricas-estaticas/code-ql/nextcloud/nextcloud-neon-acoplamento-relativo.csv",
        pre_sonar_prefix=PRE_DIR / "sonar-qube/nextcloud/nextcloud-master-genericrelease",
        neon_sonar_prefix=NEON_DIR / "metricas-estaticas/sonar-qube/nextcloud/nextcloud-master-genericrelease-neon",
        codeql_variant="genericDebug",
    ),
    ProjectSpec(
        name="Signal Android",
        slug="signal",
        loc_name="Signal-Android",
        loc_file="loc-signal.csv",
        pre_codeql_csv=PRE_DIR / "code-ql/signal/signal-main-playproddebug-com-testes-v1-acoplamento-relativo.csv",
        neon_codeql_csv=NEON_DIR / "metricas-estaticas/code-ql/signal/signal-neon-acoplamento-relativo.csv",
        pre_sonar_prefix=PRE_DIR / "sonar-qube/signal/signal-main-playprodrelease",
        neon_sonar_prefix=NEON_DIR / "metricas-estaticas/sonar-qube/signal/signal-main-playprodrelease-neon",
        codeql_variant="playProdDebug",
        codeql_note="Baseline sem suplemento wire-handler/lib (186.176 total / 89.978 fonte; com suplemento: 186.190 / 89.981).",
    ),
)


def parse_readme_baseline_loc(readme_path: Path) -> dict[str, dict[str, int]]:
    """Extrai LOC Java/Kotlin de baseline da tabela do README.md da raiz."""
    result: dict[str, dict[str, int]] = {}
    for line in readme_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 5 or cells[0] in ("Projeto", "---"):
            continue
        if re.fullmatch(r"[\d.]+", cells[3]) and re.fullmatch(r"[\d.]+", cells[4]):
            java_loc = int(cells[3].replace(".", ""))
            kotlin_loc = int(cells[4].replace(".", ""))
            result[cells[0]] = {"Java": java_loc, "Kotlin": kotlin_loc, "Total": java_loc + kotlin_loc}
    return result


def read_neon_loc(path: Path) -> dict[str, int] | None:
    """Lê LOC de Java/Kotlin de um CSV loc-<projeto>.csv."""
    if not path.exists():
        return None
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        return None
    java_loc = int(rows[0]["java"])
    kotlin_loc = int(rows[0]["kotlin"])
    return {"Java": java_loc, "Kotlin": kotlin_loc, "Total": java_loc + kotlin_loc}


def read_sonar_with_crosscheck(prefix: Path) -> tuple[dict, dict[str, int]] | None:
    """Lê *-resumo.json e confere somas por linguagem via *-arquivos-java-kotlin.csv."""
    summary_path = prefix.with_name(prefix.name + "-resumo.json")
    csv_path = prefix.with_name(prefix.name + "-arquivos-java-kotlin.csv")
    if not summary_path.exists():
        return None
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    by_lang = summary["byLanguage"]
    java_c = int(by_lang["java"]["complexity"])
    kotlin_c = int(by_lang["kotlin"]["complexity"])

    # Segunda via: somar coluna complexity diretamente no CSV de arquivos.
    csv_totals = {"java": 0, "kotlin": 0}
    with csv_path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            lang = row.get("language", "")
            val = row.get("complexity", "").strip()
            if lang in csv_totals and val:
                csv_totals[lang] += int(val)

    if csv_totals["java"] != java_c or csv_totals["kotlin"] != kotlin_c:
        raise ValueError(
            f"Divergência Sonar em {prefix}: JSON=({java_c}, {kotlin_c}) vs CSV=({csv_totals['java']}, {csv_totals['kotlin']})"
        )
    return summary, {"Java": java_c, "Kotlin": kotlin_c, "Total": java_c + kotlin_c}


def read_codeql_with_crosscheck(csv_path: Path) -> dict[str, dict[str, int]] | None:
    """Lê CSV CodeQL relativo via DictReader e confere com csv.reader posicional."""
    if not csv_path.exists():
        return None

    def empty_bucket() -> dict[str, int]:
        return {"tipos_origem": 0, "acoplamento_total": 0, "acoplamento_codigo_fonte": 0}

    primary = {"Java": empty_bucket(), "Kotlin": empty_bucket(), "Total": empty_bucket()}
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            rel = row["arquivo"]
            if Path(rel).is_absolute() or rel.startswith("/") or "/home/emill" in rel or "/home/luiz-sena" in rel or "\\" in rel:
                raise ValueError(f"Caminho absoluto detectado em {csv_path}: {rel}")
            lang = "Java" if rel.endswith(".java") else "Kotlin" if rel.endswith(".kt") else None
            if lang is None:
                raise ValueError(f"Extensão inesperada em {csv_path}: {rel}")
            tot = int(row["acoplamento_total"])
            src = int(row["acoplamento_codigo_fonte"])
            for key in (lang, "Total"):
                primary[key]["tipos_origem"] += 1
                primary[key]["acoplamento_total"] += tot
                primary[key]["acoplamento_codigo_fonte"] += src

    # Segunda via: leitor posicional sem DictReader.
    secondary = {"Java": empty_bucket(), "Kotlin": empty_bucket(), "Total": empty_bucket()}
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        idx_arq = header.index("arquivo")
        idx_tot = header.index("acoplamento_total")
        idx_src = header.index("acoplamento_codigo_fonte")
        for line in reader:
            rel = line[idx_arq]
            lang = "Java" if rel.endswith(".java") else "Kotlin"
            tot = int(line[idx_tot])
            src = int(line[idx_src])
            for key in (lang, "Total"):
                secondary[key]["tipos_origem"] += 1
                secondary[key]["acoplamento_total"] += tot
                secondary[key]["acoplamento_codigo_fonte"] += src

    if primary != secondary:
        raise ValueError(f"Divergência CodeQL em {csv_path}: {primary} != {secondary}")
    return primary


def fmt_int(val: int | str) -> str:
    if isinstance(val, str):
        return val
    return f"{val:,}".replace(",", ".")


def fmt_diff(val: int | str) -> str:
    if isinstance(val, str):
        return val
    sign = "+" if val > 0 else ""
    return f"{sign}{val:,}".replace(",", ".")


def calc_delta(before: int | None, after: int | str | None) -> tuple[str, str, str, str]:
    if before is None:
        return ("n/d", "n/d", "n/d", "n/d")
    if after is None:
        return (str(before), "n/d", "n/d", "n/d")
    if isinstance(after, str):
        return (str(before), after, "não comparável", "não comparável")
    diff = after - before
    pct = f"{(diff / before) * 100:+.2f}%" if before != 0 else "n/d"
    return (str(before), str(after), str(diff), pct)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    baseline_loc = parse_readme_baseline_loc(ROOT / "README.md")

    csv_rows: list[dict[str, str]] = []
    checks: list[str] = []

    for spec in PROJECTS:
        b_loc = baseline_loc.get(spec.name)
        n_loc = read_neon_loc(NEON_DIR / spec.loc_file)

        for lang in ("Java", "Kotlin", "Total"):
            before_v = b_loc[lang] if b_loc else None
            after_v = n_loc[lang] if n_loc else None
            b_s, a_s, d_s, p_s = calc_delta(before_v, after_v)
            csv_rows.append({
                "projeto": spec.name,
                "ferramenta": "LOC (contar_linhas)",
                "metrica": "loc",
                "linguagem": lang,
                "escopo_variante": "arquivos .java/.kt rastreados",
                "antes": b_s,
                "depois": a_s,
                "diferenca": d_s,
                "percentual": p_s,
                "status_comparacao": "ok" if n_loc else "não coletada",
                "observacao": "Baseline Pygments 2.17.2; neon Pygments 2.19.2." if n_loc else "Coleta neon adiada a pedido do usuário.",
            })

        pre_sonar = read_sonar_with_crosscheck(spec.pre_sonar_prefix)
        neo_sonar = read_sonar_with_crosscheck(spec.neon_sonar_prefix)
        if pre_sonar:
            checks.append(f"Sonar baseline {spec.name}: JSON == CSV ({pre_sonar[1]['Java']} Java, {pre_sonar[1]['Kotlin']} Kotlin)")
        if neo_sonar:
            checks.append(f"Sonar neon {spec.name}: JSON == CSV ({neo_sonar[1]['Java']} Java, {neo_sonar[1]['Kotlin']} Kotlin)")

        sonar_comparable = True
        sonar_note = "Produção."
        sonar_variant = pre_sonar[0]["metadata"]["variant"] if pre_sonar else "n/d"
        if pre_sonar and neo_sonar:
            pm, nm = pre_sonar[0]["metadata"], neo_sonar[0]["metadata"]
            diffs = []
            for field in ("variant", "serverVersion", "scannerVersion"):
                if pm.get(field) != nm.get(field):
                    diffs.append(f"{field}: {pm.get(field)} vs {nm.get(field)}")
            if diffs:
                sonar_comparable = False
                sonar_note = "Escopo/versão divergente: " + "; ".join(diffs)
        elif not neo_sonar:
            sonar_note = "Coleta neon adiada a pedido do usuário."

        for lang in ("Java", "Kotlin", "Total"):
            before_v = pre_sonar[1][lang] if pre_sonar else None
            after_v = (
                "não comparável"
                if (neo_sonar and not sonar_comparable)
                else (neo_sonar[1][lang] if neo_sonar else None)
            )
            b_s, a_s, d_s, p_s = calc_delta(before_v, after_v)
            csv_rows.append({
                "projeto": spec.name,
                "ferramenta": "SonarQube",
                "metrica": "complexidade_ciclomatica",
                "linguagem": lang,
                "escopo_variante": f"produção ({sonar_variant})",
                "antes": b_s,
                "depois": a_s,
                "diferenca": d_s,
                "percentual": p_s,
                "status_comparacao": "não comparável" if (neo_sonar and not sonar_comparable) else ("ok" if neo_sonar else "não coletada"),
                "observacao": sonar_note,
            })

        pre_cql = read_codeql_with_crosscheck(spec.pre_codeql_csv)
        neo_cql = read_codeql_with_crosscheck(spec.neon_codeql_csv)
        if pre_cql:
            checks.append(
                f"CodeQL baseline {spec.name}: DictReader == csv.reader "
                f"(tipos={pre_cql['Total']['tipos_origem']}, total={pre_cql['Total']['acoplamento_total']}, fonte={pre_cql['Total']['acoplamento_codigo_fonte']})"
            )
        if neo_cql:
            checks.append(
                f"CodeQL neon {spec.name}: DictReader == csv.reader "
                f"(tipos={neo_cql['Total']['tipos_origem']}, total={neo_cql['Total']['acoplamento_total']}, fonte={neo_cql['Total']['acoplamento_codigo_fonte']})"
            )

        cql_note = spec.codeql_note or "Produção + testes compilados na variante CodeQL."
        if not neo_cql:
            cql_note = (spec.codeql_note + " " if spec.codeql_note else "") + "Coleta neon adiada a pedido do usuário."

        for metric in ("tipos_origem", "acoplamento_total", "acoplamento_codigo_fonte"):
            for lang in ("Java", "Kotlin", "Total"):
                before_v = pre_cql[lang][metric] if pre_cql else None
                after_v = neo_cql[lang][metric] if neo_cql else None
                b_s, a_s, d_s, p_s = calc_delta(before_v, after_v)
                csv_rows.append({
                    "projeto": spec.name,
                    "ferramenta": "CodeQL",
                    "metrica": metric,
                    "linguagem": lang,
                    "escopo_variante": f"variante CodeQL ({spec.codeql_variant})",
                    "antes": b_s,
                    "depois": a_s,
                    "diferenca": d_s,
                    "percentual": p_s,
                    "status_comparacao": "ok" if neo_cql else "não coletada",
                    "observacao": cql_note,
                })

    csv_out = OUT_DIR / "comparacao-neon.csv"
    fieldnames = [
        "projeto", "ferramenta", "metrica", "linguagem", "escopo_variante",
        "antes", "depois", "diferenca", "percentual", "status_comparacao", "observacao",
    ]
    with csv_out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(csv_rows)

    md_lines = [
        "# Comparação de Métricas Estáticas — Baseline vs. Neon",
        "",
        "Comparação descritiva das métricas coletadas antes (`resultados/pre-refatoracao/`) e depois (`resultados/pos-refatoracao/neon/`) das refatorações do modelo `neon`.",
        "",
        "| Projeto | Ferramenta | Métrica | Linguagem | Antes | Depois | Diferença | % | Status |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for r in csv_rows:
        antes = fmt_int(int(r["antes"])) if r["antes"].lstrip("-").isdigit() else r["antes"]
        depois = fmt_int(int(r["depois"])) if r["depois"].lstrip("-").isdigit() else r["depois"]
        diff = fmt_diff(int(r["diferenca"])) if r["diferenca"].lstrip("-").isdigit() else r["diferenca"]
        md_lines.append(
            f"| {r['projeto']} | {r['ferramenta']} | `{r['metrica']}` | {r['linguagem']} | {antes} | {depois} | {diff} | {r['percentual']} | {r['status_comparacao']} |"
        )

    md_lines.extend([
        "",
        "## Conferência por segunda via",
        "",
        "Todos os totais foram recalculados por uma segunda via independente:",
        "",
        *[f"- {c}" for c in checks],
        "",
        "## Notas de escopo",
        "",
        "- **LOC:** baseline medido com Pygments `2.17.2`; coleta `neon` medida com Pygments `2.19.2` usando a mesma lógica léxica.",
        "- **SonarQube:** mede apenas arquivos de produção; testes são excluídos das métricas de complexidade.",
        "- **CodeQL:** inclui fontes de produção e de teste compiladas nas tarefas selecionadas; somas agregam contagens por tipo de origem (não pares únicos).",
        "- **Nextcloud Android e Signal Android:** coleta `neon` marcada como `não coletada` (adiada nesta rodada a pedido do usuário).",
        "",
    ])
    md_out = OUT_DIR / "comparacao-neon.md"
    md_out.write_text("\n".join(md_lines), encoding="utf-8")

    print(f"Gerados:\n  {csv_out}\n  {md_out}\nConferências ({len(checks)}):")
    for c in checks:
        print(" -", c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

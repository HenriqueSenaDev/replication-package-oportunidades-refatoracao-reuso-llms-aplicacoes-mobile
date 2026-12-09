import argparse
import csv
import json
import re
import os
import sys
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / "metricas-estaticas/scripts"))
from comparar_neon import read_codeql_with_crosscheck, read_sonar_with_crosscheck


def read_groups(path):
    groups = defaultdict(list)
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                groups[row["arquivo"], row["nome_tipo"]].append(row)
    return groups


def compare(project, sonar_name, capture, pre_sonar, pre_capture, commit, destination, metrics=None):
    results = root / "resultados"
    baseline = results / "pre-refatoracao/metricas-estaticas"
    model = results / "pos-refatoracao/CLAUDE-OPUS-5.5"
    after = metrics or model / "metricas-estaticas"
    output = destination / project
    output.mkdir(parents=True, exist_ok=False)
    progress = Path(os.path.relpath(model / "metricas-estaticas/EXECUCAO.md", output)).as_posix()
    pre_csv = baseline / "code-ql" / project / pre_capture
    post_csv = after / "code-ql" / project / capture
    before_sonar, _ = read_sonar_with_crosscheck(baseline / "sonar-qube" / project / pre_sonar)
    post_sonar = read_sonar_with_crosscheck(after / "sonar-qube" / project / sonar_name)
    if post_sonar and post_sonar[0]["metadata"]["repositoryCommit"] != commit:
        raise ValueError(f"Commit divergente no SonarQube de {project}")
    before_cql = read_codeql_with_crosscheck(pre_csv)
    post_cql = read_codeql_with_crosscheck(post_csv)

    unavailable = "indisponível"
    rows = []
    sonar_metrics = ("complexity", "functions", "classes", "ncloc", "lines", "files")
    for language in ("Total", "Java", "Kotlin"):
        def sonar_bucket(summary):
            if language == "Total":
                return summary["projectMeasures"]
            return summary["byLanguage"][language.lower()]

        for metric in sonar_metrics:
            before = int(sonar_bucket(before_sonar)[metric])
            value = int(sonar_bucket(post_sonar[0])[metric]) if post_sonar else None
            rows.append(("SonarQube", language, metric, before, value))
        for metric, before in before_cql[language].items():
            value = post_cql[language][metric] if post_cql else None
            rows.append(("CodeQL", language, metric, before, value))

    with (output / "resumo.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("ferramenta", "linguagem", "metrica", "antes", "depois", "variacao_pct_bruta"))
        for tool, language, metric, before, value in rows:
            percent = f"{(value - before) / before * 100:.4f}" if value is not None and before else unavailable
            writer.writerow((tool, language, metric, before, unavailable if value is None else value, percent))

    statuses = defaultdict(int)
    if post_cql:
        pre_groups = read_groups(pre_csv)
        post_groups = read_groups(post_csv)
        with (output / "tipos.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("arquivo", "nome_tipo", "status", "antes", "depois"))
            for path, name in sorted(pre_groups.keys() | post_groups.keys()):
                old = pre_groups.get((path, name), [])
                new = post_groups.get((path, name), [])
                if max(len(old), len(new)) > 1:
                    status = "agrupamento ambíguo"
                elif old and new:
                    status = "correspondência"
                else:
                    status = "somente antes" if old else "somente depois"
                statuses[status] += 1
                writer.writerow((path, name, status, json.dumps(old, ensure_ascii=False), json.dumps(new, ensure_ascii=False)))
    ql_outputs = after / "code-ql" / project
    coverage = sorted(ql_outputs.glob("*-auditoria-cobertura.txt"))
    report = [
        f"# {project.capitalize()} Android — métricas pós-refatoração",
        "",
        f"Commit pós-refatoração: `{commit}`.",
        "",
        "| Métrica | Antes | Depois |",
        "| --- | ---: | ---: |",
    ]
    for tool, language, metric, before, value in rows:
        if language == "Total" or metric == "complexity":
            report.append(f"| {tool} · {language} · {metric} | {before} | {unavailable if value is None else value} |")
    report += [
        "",
        "[Resumo CSV](resumo.csv). Os percentuais no CSV são diferenças brutas entre as coletas.",
        "",
    ]
    if not post_sonar:
        report.append(f"SonarQube indisponível. Os detalhes estão no [registro de progresso]({progress}).")
    else:
        sonar_info = post_sonar[0]["metadata"]
        report.append(
            f"SonarQube {sonar_info['serverVersion']} · `{sonar_info['variant']}` · "
            f"análise `{sonar_info['analysisId']}` com estado `{sonar_info['analysisStatus']}`."
        )
    if not post_cql:
        report.append(f"CodeQL comparável indisponível. Os detalhes estão no [registro de progresso]({progress}).")
    if project == "signal":
        report.append("O baseline CodeQL integra a captura principal e a captura complementar de `wire-handler/lib`.")
        if post_sonar and any("BidiUtil.kt" in warning for warning in sonar_info.get("warnings", ())):
            report.append("O aviso de codificação UTF-8 em `BidiUtil.kt` foi registrado nas duas coletas SonarQube.")
    if statuses:
        report += [
            "",
            "[Comparação por tipo](tipos.csv). A chave é o par caminho relativo e nome do tipo. A linha é preservada em cada registro. Chaves com mais de um registro em qualquer versão são agrupadas como ambíguas.",
            "",
            *(f"- {key}: {count}" for key, count in sorted(statuses.items())),
        ]
        pre_paths = {path for path, _ in pre_groups}
        post_paths = {path for path, _ in post_groups}
        report += [
            "",
            f"Caminhos com registros na consulta CodeQL antes/depois: {len(pre_paths)}/{len(post_paths)}. "
            f"Comuns: {len(pre_paths & post_paths)}. Exclusivos do pré: {len(pre_paths - post_paths)}. "
            f"Exclusivos do pós: {len(post_paths - pre_paths)}.",
        ]
    if coverage:
        report += [
            "",
            "Auditoria de arquivos rastreados no arquivo de fontes do CodeQL:",
            "",
        ]
        for path in coverage:
            audit = path.read_text(encoding="utf-8")
            tracked = int(re.search(r"Tracked Java/Kotlin files: (\d+)", audit)[1])
            missing = int(re.search(r"Missing tracked files: (\d+)", audit)[1])
            link = Path(os.path.relpath(path, output)).as_posix()
            report.append(f"- {tracked - missing}/{tracked} arquivos presentes. [Auditoria {path.stem}]({link})")
        report += ["", "A presença no arquivo de fontes mede cobertura de arquivos. A precisão semântica depende da extração."]
    (output / "relatorio.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    return dict(statuses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compara as coletas globais do Claude Opus 5.5.")
    parser.add_argument("--saida", type=Path, required=True, help="diretório pai dos relatórios novos")
    parser.add_argument("--projeto", choices=("nextcloud", "signal"), help="projeto selecionado")
    parser.add_argument("--metricas", type=Path, help="raiz alternativa das métricas pós-refatoração")
    args = parser.parse_args()
if __name__ == "__main__" and args.projeto in (None, "nextcloud"):
    print("Nextcloud:", compare(
        "nextcloud", "nextcloud-pos-claude-opus-5.5-genericrelease",
        "nextcloud-pos-claude-opus-5.5-genericdebug-acoplamento-relativo.csv",
        "nextcloud-master-genericrelease",
        "nextcloud-master-genericdebug-com-testes-v3-acoplamento-relativo.csv",
        "d3432835b10a2a597989d7dc67b57611c3eb0ca7",
        args.saida, args.metricas,
    ))
if __name__ == "__main__" and args.projeto in (None, "signal"):
    print("Signal:", compare(
        "signal", "signal-pos-claude-opus-5.5-playprodrelease",
        "signal-pos-claude-opus-5.5-playproddebug-acoplamento-relativo-com-wire-handler.csv",
        "signal-main-playprodrelease",
        "signal-main-playproddebug-com-testes-v1-acoplamento-relativo-com-wire-handler.csv",
        "2404e3769584de985a6e17e17c6ad8529daf9e2d",
        args.saida, args.metricas,
    ))

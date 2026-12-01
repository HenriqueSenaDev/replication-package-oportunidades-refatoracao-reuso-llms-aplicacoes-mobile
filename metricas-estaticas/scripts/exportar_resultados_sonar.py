#!/usr/bin/env python3
"""Exporta medidas de uma análise SonarQube para JSON e CSV reproduzíveis."""

import argparse
import base64
import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

METRICS = ("complexity", "functions", "classes", "ncloc", "files", "lines")
LANGUAGES = ("java", "kotlin")


class SonarApi:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip("/")
        credentials = base64.b64encode(f"{token}:".encode()).decode()
        self.headers = {"Authorization": f"Basic {credentials}"}

    def get(self, endpoint: str, params: dict | None = None):
        query = urllib.parse.urlencode(params or {})
        url = f"{self.base_url}/api/{endpoint}"
        if query:
            url = f"{url}?{query}"
        request = urllib.request.Request(url, headers=self.headers)
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            detail = error.read().decode(errors="replace")
            raise RuntimeError(f"Sonar API {endpoint} retornou HTTP {error.code}: {detail}") from error


def measure_map(measures):
    return {item["metric"]: item.get("value", "") for item in measures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="URL base do servidor, por exemplo http://127.0.0.1:9000")
    parser.add_argument("--project-key", required=True)
    parser.add_argument("--ce-task-id", required=True, help="ID informado em app/build/sonar-cli/report-task.txt")
    parser.add_argument("--commit", required=True)
    parser.add_argument("--variant", required=True)
    parser.add_argument("--scanner-version", required=True)
    parser.add_argument("--log", type=Path, help="log opcional para registrar avisos")
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    token = os.environ.get("SONAR_TOKEN")
    if not token:
        parser.error("defina SONAR_TOKEN no ambiente; não passe o token em argumentos")

    api = SonarApi(args.url, token)
    task = api.get("ce/task", {"id": args.ce_task_id})["task"]
    if task.get("status") != "SUCCESS" or not task.get("analysisId"):
        raise RuntimeError(f"A tarefa de processamento Sonar não terminou com sucesso: {task.get('status')}")

    project = api.get("measures/component", {
        "component": args.project_key,
        "metricKeys": ",".join(METRICS),
    })["component"]
    project_measures = measure_map(project.get("measures", []))

    components = []
    page = 1
    while True:
        result = api.get("measures/component_tree", {
            "component": args.project_key,
            "metricKeys": ",".join(METRICS),
            "ps": 500,
            "p": page,
        })
        components.extend(result.get("components", []))
        paging = result["paging"]
        if len(components) >= paging["total"]:
            break
        page += 1

    files = [
        component for component in components
        if component.get("qualifier") == "FIL" and component.get("language") in LANGUAGES
    ]
    by_language = {}
    for language in LANGUAGES:
        language_files = [component for component in files if component["language"] == language]
        by_language[language] = {"files": len(language_files)}
        for metric in ("complexity", "functions", "classes", "ncloc", "lines"):
            by_language[language][metric] = sum(
                int(measure_map(component.get("measures", [])).get(metric) or 0)
                for component in language_files
            )

    warnings = []
    if args.log is not None and args.log.exists():
        for line in args.log.read_text(encoding="utf-8", errors="replace").splitlines():
            if " WARN " in line:
                message = line.split(" WARN ", 1)[1].strip()
                if message not in warnings:
                    warnings.append(message)

    metadata = {
        "serverVersion": api.get("system/status").get("version"),
        "analysisId": task["analysisId"],
        "analysisStatus": task["status"],
        "executedAt": task.get("executedAt"),
        "scannerVersion": args.scanner_version,
        "repositoryCommit": args.commit,
        "variant": args.variant,
        "productionFilesIndexed": len(files),
        "testFilesIndexed": sum(component.get("qualifier") == "UTS" for component in components),
        "note": args.note,
        "warnings": warnings,
    }
    summary = {
        "metadata": metadata,
        "projectMeasures": project_measures,
        "productionFileCount": len(files),
        "testFileCount": metadata["testFilesIndexed"],
        "byLanguage": by_language,
    }
    full = {
        "metadata": metadata,
        "projectMeasures": [{"metric": key, "value": value} for key, value in project_measures.items()],
        "components": components,
    }
    execution = {
        "metadata": metadata,
        "projectMeasures": project_measures,
        "scannerCommand": (
            "SONAR_TOKEN=$SONAR_TOKEN sonar-scanner -Dproject.settings="
            "../../metricas-estaticas/configuracoes/sonar/" + args.output_prefix.name + ".properties"
        ),
        "compilationDuringSonar": "none; used previously generated variant bytecodes",
        "computeEngineTaskId": args.ce_task_id,
        "warnings": warnings,
    }

    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    with args.output_prefix.with_name(args.output_prefix.name + "-arquivos-java-kotlin.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(("qualifier", "path", "language", "codeSet", *METRICS))
        for component in sorted(files, key=lambda item: item.get("path", "")):
            measures = measure_map(component.get("measures", []))
            writer.writerow((component["qualifier"], component.get("path", ""), component["language"], "production", *(measures.get(metric, "") for metric in METRICS)))

    for suffix, value in (("-resumo.json", summary), ("-arquivos.json", full), ("-execucao.json", execution)):
        with args.output_prefix.with_name(args.output_prefix.name + suffix).open("w", encoding="utf-8") as stream:
            json.dump(value, stream, indent=2, ensure_ascii=False)
            stream.write("\n")

    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, KeyError, ValueError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        sys.exit(1)

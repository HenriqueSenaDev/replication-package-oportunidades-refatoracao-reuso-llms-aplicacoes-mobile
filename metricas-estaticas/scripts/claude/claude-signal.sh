#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
metrics="${CLAUDE_METRICAS:-$root/resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas}"
base="${CLAUDE_WORKSPACE:-$HOME/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile}"
export ANDROID_HOME=~/Android/Sdk
clone="$base/repositorios/Signal-Android-claude-opus-5.5"
cd "$clone"
test "$(git rev-parse HEAD)" = 2404e3769584de985a6e17e17c6ad8529daf9e2d
test -z "$(git status --porcelain)"
scripts="$root/metricas-estaticas/scripts"
logs="$root/ferramentas/logs-claude"
mkdir -p "$logs"
case "$1" in
  build)
    ./gradlew --version
    # Use the study's unchanged task list with the Linux checkout and WSL heap limit.
    sed -e 's/\r$//' -e '/^STUDY_ROOT=/d' -e '/^cd /d' -e 's/-Xmx6g/-Xmx4g/g' \
      -e 's/ -XX:+UseParallelGC -XX:MaxMetaspaceSize=1g//g' \
      -e '/^  --no-daemon/a\  --max-workers=2' "$scripts/compilar_signal_sonar.sh" |
      bash 2>&1 | tee -a "$logs/signal-sonar-build-retomada.log"
    ./gradlew --no-daemon --max-workers=2 --no-configuration-cache \
      '-Dorg.gradle.jvmargs=-Xmx4g -Dfile.encoding=UTF-8' \
      -Pkotlin.compiler.execution.strategy=in-process \
      -I "$scripts/gerar_classpath_signal_sonar.init.gradle" :Signal-Android:dumpSonarClasspath \
      2>&1 | tee -a "$logs/signal-sonar-classpath-retomada.log"
    ;;
  codeql)
    codeql="$base/ferramentas/codeql/codeql"
    work="$base/ferramentas/claude-signal-codeql"
    output="$metrics/code-ql/signal"
    mkdir -p "$work" "$output"
    run=$(mktemp -d "$work/run.XXXXXXXX")
    prefix="$output/signal-pos-claude-opus-5.5-playproddebug"
    test ! -e "$prefix-acoplamento-relativo.csv"
    "$codeql" database create "$run/main" --language=java-kotlin --ram=2500 --threads=2 \
      --command='./gradlew --no-daemon --max-workers=2 --no-build-cache --no-configuration-cache --rerun-tasks -Dorg.gradle.jvmargs=-Xmx4g -Pkotlin.compiler.execution.strategy=in-process :Signal-Android:assemblePlayProdDebug :Signal-Android:compilePlayProdDebugUnitTestSources :Signal-Android:compilePlayProdDebugAndroidTestSources :Signal-Android:compilePlayProdDebugScreenshotTestSources compileDebugKotlin compileDebugJavaWithJavac compileDebugUnitTestSources compileDebugAndroidTestSources compileDebugScreenshotTestSources assembleDebugTestFixtures compileKotlin compileJava compileTestKotlin compileTestJava' \
      2>&1 | tee "$output/codeql-database-create.log"
    collect() {
      local database=$1 artifact=$2
      "$codeql" query run "$root/metricas-estaticas/consultas/acoplamento/acoplamento.ql" \
        --database="$database" --output="$artifact-acoplamento.bqrs" --threads=2 --ram=3000
      "$codeql" bqrs decode --format=csv --output="$artifact-acoplamento.csv" "$artifact-acoplamento.bqrs"
      python3 "$scripts/normalizar_csv_codeql.py" "$clone" \
        "$artifact-acoplamento.csv" "$artifact-acoplamento-relativo.csv"
      python3 "$scripts/auditar_cobertura_codeql.py" "$clone" "$database/src.zip" \
        > "$artifact-auditoria-cobertura.txt"
    }
    collect "$run/main" "$prefix"
    "$codeql" database create "$run/wire" --source-root="$clone" --language=java-kotlin --ram=2500 --threads=2 \
      --command='bash wire-handler/gradlew -p wire-handler --no-daemon --max-workers=2 --no-build-cache --rerun-tasks -Pkotlin.compiler.execution.strategy=in-process :lib:compileKotlin' \
      2>&1 | tee "$output/wire-codeql-database-create.log"
    collect "$run/wire" "$prefix-wire-handler"
    python3 - "$prefix" <<'PY'
import csv
import sys
from pathlib import Path

prefix = sys.argv[1]
def read(suffix):
    with Path(prefix + suffix).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)

header, main = read("-acoplamento-relativo.csv")
wire_header, wire = read("-wire-handler-acoplamento-relativo.csv")
assert header == wire_header
wire = [row for row in wire if row["arquivo"].startswith("wire-handler/lib/")]
assert wire, "Captura complementar sem registros em wire-handler/lib"
main_paths = {row["arquivo"] for row in main}
assert main_paths.isdisjoint(row["arquivo"] for row in wire), "Sobreposição entre capturas"
with Path(prefix + "-acoplamento-relativo-com-wire-handler.csv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=header)
    writer.writeheader()
    writer.writerows(main + wire)
PY
    ;;
  *) exit 2 ;;
esac

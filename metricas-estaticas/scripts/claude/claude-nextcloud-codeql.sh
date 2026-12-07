#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
metrics="${CLAUDE_METRICAS:-$root/resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas}"
base="${CLAUDE_WORKSPACE:-$HOME/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile}"
export ANDROID_HOME=~/Android/Sdk
codeql="$base/ferramentas/codeql/codeql"
clone="$base/repositorios/nextcloud-claude-opus-5.5"
cd "$clone"
test "$(git rev-parse HEAD)" = d3432835b10a2a597989d7dc67b57611c3eb0ca7
test -z "$(git status --porcelain)"
work="$base/ferramentas/claude-nextcloud-codeql"
output="$metrics/code-ql/nextcloud"
mkdir -p "$work" "$output"
run=$(mktemp -d "$work/run.XXXXXXXX")
prefix="$output/nextcloud-pos-claude-opus-5.5-genericdebug"
test ! -e "$prefix-acoplamento-relativo.csv"
"$codeql" resolve languages
"$codeql" database create "$run/db" --language=java-kotlin --ram=3500 --threads=2 \
  --command='./gradlew --no-daemon --max-workers=2 --no-build-cache --rerun-tasks -Dorg.gradle.jvmargs=-Xmx3g -Pkotlin.compiler.execution.strategy=in-process :app:assembleGenericDebug :app:testGenericDebugUnitTest :app:assembleGenericDebugAndroidTest' \
  2>&1 | tee "$output/codeql-database-create.log"
"$codeql" query run "$root/metricas-estaticas/consultas/acoplamento/acoplamento.ql" \
  --database="$run/db" --output="$prefix-acoplamento.bqrs" --threads=2 --ram=3000
"$codeql" bqrs decode --format=csv --output="$prefix-acoplamento.csv" "$prefix-acoplamento.bqrs"
python3 "$root/metricas-estaticas/scripts/normalizar_csv_codeql.py" "$clone" \
  "$prefix-acoplamento.csv" "$prefix-acoplamento-relativo.csv"
python3 "$root/metricas-estaticas/scripts/auditar_cobertura_codeql.py" "$clone" "$run/db/src.zip" \
  > "$prefix-auditoria-cobertura.txt"

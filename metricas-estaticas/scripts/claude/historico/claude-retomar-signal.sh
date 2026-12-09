#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")/.." && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
logs="$root/ferramentas/logs-claude"
mkdir -p "$logs"
exec 9>"$logs/signal-retomada.lock"
flock -n 9 || exit 1
exec >>"$logs/signal-retomada.log" 2>&1
results="$root/resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas"
sonar="$results/sonar-qube/signal/signal-pos-claude-opus-5.5-playprodrelease"
codeql="$results/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug"
stage() {
  local label=$1 status=0
  shift
  "$@" || status=$?
  printf '%s %s exit=%s\n' "$(date -Is)" "$label" "$status" | tee -a "$logs/etapas.log"
  return "$status"
}
if [[ ! -s "$sonar-resumo.json" ]]; then
  if ! grep -qs 'BUILD SUCCESSFUL' "$logs/signal-sonar-classpath-retomada.log"; then
    stage signal-build-retomada bash "$script_dir/claude-signal.sh" build || true
  fi
  if grep -qs 'BUILD SUCCESSFUL' "$logs/signal-sonar-classpath-retomada.log"; then
    stage signal-sonar-retomada bash "$script_dir/claude-sonar.sh" signal || true
  fi
fi
server=~/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile/ferramentas/sonarqube-26.11.0.134175/bin/linux-x86-64/sonar.sh
if curl -fsS --max-time 5 http://127.0.0.1:9000/api/system/status >/dev/null; then
  stage signal-sonar-stop timeout 180 env SONAR_JAVA_PATH=/usr/lib/jvm/java-21-openjdk-amd64/bin/java "$server" stop || true
fi
if [[ ! -s "$codeql-acoplamento-relativo-com-wire-handler.csv" ]]; then
  stage signal-codeql-retomada bash "$script_dir/claude-signal.sh" codeql || true
fi
stage signal-comparacao-retomada python3 "$script_dir/claude-comparar.py" --projeto signal --saida "$(mktemp -d "$logs/comparacao-signal.XXXXXXXX")"

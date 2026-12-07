#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")/.." && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
logs="$root/ferramentas/logs-claude"
mkdir -p "$logs"
server=~/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile/ferramentas/sonarqube-26.11.0.134175/bin/linux-x86-64/sonar.sh
stage() {
  local name=$1 status
  shift
  if "$@"; then status=0; else status=$?; fi
  printf '%s %s exit=%s\n' "$(date -Is)" "$name" "$status" | tee -a "$logs/etapas.log"
  return "$status"
}
stop_sonar() {
  SONAR_JAVA_PATH=/usr/lib/jvm/java-21-openjdk-amd64/bin/java "$server" stop
}
if grep -q 'BUILD SUCCESSFUL' "$logs/nextcloud-sonar-build.log"; then
  stage nextcloud-sonar bash "$script_dir/claude-sonar.sh" nextcloud || true
fi
stage sonar-stop-nextcloud stop_sonar || true
stage nextcloud-codeql bash "$script_dir/claude-nextcloud-codeql.sh" || true
if stage signal-build bash "$script_dir/claude-signal.sh" build; then
  stage signal-sonar bash "$script_dir/claude-sonar.sh" signal || true
  stage sonar-stop-signal stop_sonar || true
fi
stage signal-codeql bash "$script_dir/claude-signal.sh" codeql || true
stage comparacao python3 "$script_dir/claude-comparar.py" --saida "$(mktemp -d "$logs/comparacao.XXXXXXXX")"

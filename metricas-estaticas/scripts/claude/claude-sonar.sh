#!/usr/bin/env bash
set -euo pipefail
umask 077
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
metrics="${CLAUDE_METRICAS:-$root/resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas}"
tools="${CLAUDE_WORKSPACE:-$HOME/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile}/ferramentas"
server="$tools/sonarqube-26.11.0.134175"
scanner="$tools/sonar-scanner-7.2.0.5079-linux-x64/bin/sonar-scanner"
url=http://127.0.0.1:9000
token_file="$tools/.sonar-claude-token"
password_file="$tools/.sonar-claude-admin"
project=${1:-setup}

if ! curl -fsS --max-time 5 "$url/api/system/status" >/dev/null 2>&1 &&
  ! SONAR_JAVA_PATH=/usr/lib/jvm/java-21-openjdk-amd64/bin/java "$server/bin/linux-x86-64/sonar.sh" status >/dev/null 2>&1; then
  SONAR_JAVA_PATH=/usr/lib/jvm/java-21-openjdk-amd64/bin/java \
    SONAR_WEB_HOST=127.0.0.1 "$server/bin/linux-x86-64/sonar.sh" start
fi
for attempt in {1..120}; do
  if curl -fsS --max-time 5 "$url/api/system/status" 2>/dev/null | grep -q '"status":"UP"'; then
    break
  fi
  sleep 2
done
curl -fsS "$url/api/system/status" | grep '"status":"UP"'
test "$(curl -fsS "$url/api/server/version")" = 26.11.0.134175

if [[ ! -s "$token_file" ]]; then
  if [[ ! -s "$password_file" ]]; then
    printf 'Aa1!%s\n' "$(openssl rand -hex 24)" > "$password_file"
  fi
  password=$(cat "$password_file")
  if ! curl -fsS -u "admin:$password" "$url/api/authentication/validate" | grep -q '"valid":true'; then
    if [[ "$password" =~ ^[a-f0-9]{48}$ ]]; then
      password="Aa1!$password"
      printf '%s\n' "$password" > "$password_file"
    fi
    curl -sS --fail-with-body -u admin:admin -X POST "$url/api/users/change_password" \
      --data-urlencode login=admin --data-urlencode previousPassword=admin \
      --data-urlencode "password=$password"
  fi
  curl -fsS -u "admin:$password" -X POST "$url/api/user_tokens/generate" --data-urlencode type=USER_TOKEN \
    --data-urlencode "name=claude-metricas-$(date +%s)" \
    | python3 -c 'import json,sys; print(json.load(sys.stdin)["token"])' > "$token_file"
fi
export SONAR_TOKEN
SONAR_TOKEN=$(cat "$token_file")
curl -fsS -u "$SONAR_TOKEN:" "$url/api/authentication/validate" | grep -q '"valid":true'
if [[ "$project" == setup ]]; then
  exit 0
fi
case "$project" in
  nextcloud)
    clone=nextcloud-claude-opus-5.5
    settings=nextcloud-master-genericrelease
    variant=genericRelease
    workdir=app/build/sonar-cli
    extra=()
    ;;
  signal)
    clone=Signal-Android-claude-opus-5.5
    settings=signal-main-playprodrelease
    variant=playProdRelease
    workdir=build/sonar-cli
    ;;
  *) exit 2 ;;
esac
cd "$tools/../repositorios/$clone"
if [[ "$project" == signal ]]; then
  extra=("-Dsonar.java.libraries=$(cat app/build/sonar-java-libraries.txt)")
fi
key="$project-pos-claude-opus-5.5-${variant,,}"
output="$metrics/sonar-qube/$project"
mkdir -p "$output"
test ! -e "$output/$key-resumo.json"
log="$output/$key.log"
if [[ -e "$log" ]]; then
  log="$output/$key-$(date +%Y%m%dT%H%M%S).log"
fi
SONAR_SCANNER_JAVA_OPTS="${CLAUDE_SCANNER_JAVA_OPTS:--Xmx2g}" "$scanner" \
  "-Dproject.settings=$root/metricas-estaticas/configuracoes/sonar/$settings.properties" \
  "-Dsonar.projectKey=$key" "-Dsonar.projectName=$key" "${extra[@]}" 2>&1 | tee "$log"
task=$(sed -n 's/^ceTaskId=//p' "$workdir/report-task.txt")
test -n "$task"
for attempt in {1..120}; do
  status=$(curl -fsS -u "$SONAR_TOKEN:" "$url/api/ce/task?id=$task" |
    python3 -c 'import json,sys; print(json.load(sys.stdin)["task"]["status"])')
  case "$status" in
    SUCCESS) break ;;
    PENDING|IN_PROGRESS) sleep 2 ;;
    *) echo "SonarQube CE: $status"; exit 1 ;;
  esac
done
test "$status" = SUCCESS
python3 "$root/metricas-estaticas/scripts/exportar_resultados_sonar.py" \
  --url "$url" --project-key "$key" --ce-task-id "$task" --commit "$(git rev-parse HEAD)" \
  --variant "$variant" --scanner-version 'SonarScanner CLI 7.2.0.5079' --log "$log" \
  --output-prefix "$output/$key"

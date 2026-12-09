#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
base="${CLAUDE_WORKSPACE:-$HOME/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile}"
export ANDROID_HOME=~/Android/Sdk
"$base/ferramentas/codeql/codeql" version
find "$base/ferramentas" -maxdepth 4 \( -name sonar-scanner -o -name sonar.sh \)
ls "$ANDROID_HOME"
mkdir -p "$base/repositorios" "$root/ferramentas/logs-claude"
cd "$base/repositorios"
if [[ ! -d nextcloud-claude-opus-5.5 ]]; then
  git clone --depth 1 --branch refatoracao/claude-opus-5.5 https://github.com/LayssaOliveira26/android.git nextcloud-claude-opus-5.5
fi
cd nextcloud-claude-opus-5.5
test "$(git rev-parse HEAD)" = d3432835b10a2a597989d7dc67b57611c3eb0ca7
test -z "$(git status --porcelain)"
bash ./gradlew --version
bash ./gradlew --no-daemon --max-workers=2 \
  '-Dorg.gradle.jvmargs=-Xmx2g -Dfile.encoding=UTF-8 -XX:+UseParallelGC -XX:MaxMetaspaceSize=512m' \
  -Pkotlin.compiler.execution.strategy=in-process \
  :app:compileGenericReleaseKotlin :app:compileGenericReleaseJavaWithJavac \
  2>&1 | tee "$root/ferramentas/logs-claude/nextcloud-sonar-build.log"

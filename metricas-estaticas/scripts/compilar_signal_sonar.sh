#!/usr/bin/env bash
set -euo pipefail

STUDY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$STUDY_ROOT/repositorios/Signal-Android"

COMMON_ARGS=(
  --no-daemon
  --no-parallel
  --max-workers=1
  --no-configuration-cache
  -Pkotlin.compiler.execution.strategy=in-process
)

./gradlew "${COMMON_ARGS[@]}" \
  -Dorg.gradle.jvmargs='-Xmx6g -Dfile.encoding=UTF-8 -XX:+UseParallelGC -XX:MaxMetaspaceSize=1g' \
  :Signal-Android:compilePlayProdReleaseKotlin \
  :Signal-Android:compilePlayProdReleaseJavaWithJavac \
  2>&1 | tee "$STUDY_ROOT/resultados/metricas-estaticas/pre-refatoracao/sonarqube/signal-playprodrelease-build.log"

./gradlew "${COMMON_ARGS[@]}" \
  -Dorg.gradle.jvmargs='-Xmx6g -Dfile.encoding=UTF-8 -XX:+UseParallelGC -XX:MaxMetaspaceSize=1g' \
  :demo:paging:compileReleaseKotlin :demo:paging:compileReleaseJavaWithJavac \
  :demo:device-transfer:compileReleaseKotlin :demo:device-transfer:compileReleaseJavaWithJavac \
  :demo:donations:compileReleaseKotlin :demo:donations:compileReleaseJavaWithJavac \
  :demo:contacts:compileReleaseKotlin :demo:contacts:compileReleaseJavaWithJavac \
  :demo:qr:compileReleaseKotlin :demo:qr:compileReleaseJavaWithJavac \
  :demo:spinner:compileReleaseKotlin :demo:spinner:compileReleaseJavaWithJavac \
  :demo:video:compileReleaseKotlin :demo:video:compileReleaseJavaWithJavac \
  :demo:image-editor:compileReleaseKotlin :demo:image-editor:compileReleaseJavaWithJavac \
  :demo:debuglogs-viewer:compileReleaseKotlin :demo:debuglogs-viewer:compileReleaseJavaWithJavac \
  :demo:registration:compileReleaseKotlin :demo:registration:compileReleaseJavaWithJavac \
  :demo:camera:compileReleaseKotlin :demo:camera:compileReleaseJavaWithJavac \
  :demo:media-keyboard:compileReleaseKotlin :demo:media-keyboard:compileReleaseJavaWithJavac \
  :demo:apng:compileReleaseKotlin :demo:apng:compileReleaseJavaWithJavac \
  :demo:list-detail:compileReleaseKotlin :demo:list-detail:compileReleaseJavaWithJavac \
  :screener:compileReleaseKotlin :screener:compileReleaseJavaWithJavac \
  :fast-lint:compileKotlin :fast-lint:compileJava \
  :lintchecks:compileKotlin :lintchecks:compileJava \
  2>&1 | tee "$STUDY_ROOT/resultados/metricas-estaticas/pre-refatoracao/sonarqube/signal-auxiliary-modules-build.log"

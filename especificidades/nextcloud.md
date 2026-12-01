# Nextcloud Android — especificidades de extração
## Ambiente e variantes
Use JDK 21, Gradle Wrapper do projeto e Android SDK 37.0. A variante CodeQL é `genericDebug`; a análise Sonar usa `genericRelease`. O módulo `appscan` não está disponível na variante `generic`. Os comandos partem da raiz da pesquisa, salvo quando indicado.
Instale a plataforma Android necessária:
```bash
"$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" \
  --sdk_root="$ANDROID_HOME" "platforms;android-37.0"
```

## CodeQL — criar a base
Execute no clone `repositorios/nextcloud-android`. O comando utilizado inclui `testGenericDebugUnitTest` e, portanto, **executa testes unitários**. Escolha um novo caminho de base se ele já existir.
```bash
mkdir -p resultados/pre-refatoracao/metricas-estaticas/code-ql/nextcloud
cd repositorios/nextcloud-android
../../ferramentas/codeql/codeql database create \
  ../../resultados/pre-refatoracao/metricas-estaticas/code-ql/nextcloud/nextcloud-master-genericdebug-com-testes-v3 \
  --language=java-kotlin --threads=1 --ram=3500 \
  --command='./gradlew --no-daemon --no-build-cache --rerun-tasks --no-parallel --max-workers=1 -Dorg.gradle.jvmargs=-Xmx2g -Pkotlin.compiler.execution.strategy=in-process :app:assembleGenericDebug :app:testGenericDebugUnitTest :app:assembleGenericDebugAndroidTest'
cd ../..
```

## SonarQube — compilar e analisar
No clone `repositorios/nextcloud-android`, compile as fontes de produção:
```bash
cd repositorios/nextcloud-android
./gradlew --no-daemon --no-parallel --max-workers=1 \
  -Dorg.gradle.jvmargs='-Xmx2g -Dfile.encoding=UTF-8 -XX:+UseParallelGC -XX:MaxMetaspaceSize=512m' \
  -Pkotlin.compiler.execution.strategy=in-process \
  :app:compileGenericReleaseKotlin :app:compileGenericReleaseJavaWithJavac
cd ../..
```

Com o servidor ativo, `SONAR_TOKEN` e `SONAR_SCANNER` definidos, execute:
```bash
cd repositorios/nextcloud-android
SONAR_TOKEN="$SONAR_TOKEN" SONAR_SCANNER_OPTS=-Xmx3g "$SONAR_SCANNER" \
  -Dproject.settings=../../metricas-estaticas/configuracoes/sonar/nextcloud-master-genericrelease.properties
cd ../..
```

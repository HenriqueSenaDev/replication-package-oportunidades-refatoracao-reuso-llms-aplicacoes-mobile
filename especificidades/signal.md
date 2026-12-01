# Signal Android — especificidades de extração
## Ambiente e variantes
Use JDK 21, Gradle Wrapper do projeto, plataforma Android 37.0, build tools 36.0.0, NDK 28.0.13004108 e CMake 3.22.1. A variante CodeQL é `playProdDebug`; a análise Sonar usa `playProdRelease`. Os comandos partem da raiz da pesquisa, salvo indicação contrária.
## CodeQL — criar a base
O comando seguinte captura a variante principal e os testes selecionados. Ele não inclui o sub-build `wire-handler/lib`; a extração unificada permanece pendente no caderno. Escolha um novo caminho de base se ele já existir.
```bash
mkdir -p resultados/pre-refatoracao/metricas-estaticas/code-ql/signal
cd repositorios/Signal-Android
../../ferramentas/codeql/codeql database create \
  ../../resultados/pre-refatoracao/metricas-estaticas/code-ql/signal/signal-main-playproddebug-com-testes-v1 \
  --language=java-kotlin --threads=1 --ram=2500 \
  --command='./gradlew --no-daemon --no-build-cache --no-configuration-cache --rerun-tasks --no-parallel --max-workers=1 -Dorg.gradle.jvmargs=-Xmx4g -Pkotlin.compiler.execution.strategy=in-process :Signal-Android:assemblePlayProdDebug :Signal-Android:compilePlayProdDebugUnitTestSources :Signal-Android:compilePlayProdDebugAndroidTestSources :Signal-Android:compilePlayProdDebugScreenshotTestSources compileDebugKotlin compileDebugJavaWithJavac compileDebugUnitTestSources compileDebugAndroidTestSources compileDebugScreenshotTestSources assembleDebugTestFixtures compileKotlin compileJava compileTestKotlin compileTestJava'
cd ../..
```

## SonarQube — compilar e analisar
Compile as fontes de produção e os módulos auxiliares selecionados com o [script de compilação](../metricas-estaticas/scripts/compilar_signal_sonar.sh):
```bash
bash metricas-estaticas/scripts/compilar_signal_sonar.sh
```

Para gerar o classpath Java, execute no clone:
```bash
cd repositorios/Signal-Android
./gradlew --no-daemon --no-parallel --max-workers=1 --no-configuration-cache \
  -Dorg.gradle.jvmargs='-Xmx3g -Dfile.encoding=UTF-8 -XX:+UseParallelGC -XX:MaxMetaspaceSize=1g' \
  -Pkotlin.compiler.execution.strategy=in-process \
  -I ../../metricas-estaticas/scripts/gerar_classpath_signal_sonar.init.gradle \
  :Signal-Android:dumpSonarClasspath
cd ../..
```

Com o servidor ativo, `SONAR_TOKEN` e `SONAR_SCANNER` definidos, execute no clone:
```bash
cd repositorios/Signal-Android
SONAR_TOKEN="$SONAR_TOKEN" "$SONAR_SCANNER" \
  -Dproject.settings=../../metricas-estaticas/configuracoes/sonar/signal-main-playprodrelease.properties \
  -Dsonar.java.libraries="$(cat app/build/sonar-java-libraries.txt)"
cd ../..
```

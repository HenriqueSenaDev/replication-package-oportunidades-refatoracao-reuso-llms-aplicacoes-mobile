# SeriesGuide — especificidades de extração
## Ambiente e variante
Use JDK 21, Android SDK 36, o Gradle Wrapper do projeto e a variante `pureDebug`. O projeto utiliza os módulos `app`, `api`, `backend` e `widgets`. Os comandos partem da raiz da pesquisa.
## Preparar o worktree e o scanner
Crie o worktree e aplique o patch de configuração Sonar:
```bash
git -C repositorios/SeriesGuide worktree add --detach \
  ../SeriesGuide-codeql d80704ab561a411d17c9454330930281265b72b8
```

```bash
git -C repositorios/SeriesGuide-codeql apply \
    ../../metricas-estaticas/configuracoes/sonar/seriesguide-sonar.patch
```

O patch configura o scanner Gradle e a variante. O build usa um arquivo `app/google-services.json` de placeholder; não use credenciais reais.
## CodeQL — criar a base
As tarefas compilam as fontes de produção e testes selecionadas. Escolha um novo caminho de base se ele já existir.
```bash
mkdir -p resultados/pre-refatoracao/metricas-estaticas/code-ql/seriesguide
cd repositorios/SeriesGuide-codeql
../../ferramentas/codeql/codeql database create \
  ../../resultados/pre-refatoracao/metricas-estaticas/code-ql/seriesguide/seriesguide-main-puredebug-com-testes \
  --language=java-kotlin --threads=1 --ram=1800 \
  --command='./gradlew --no-daemon --no-build-cache --rerun-tasks --no-parallel --max-workers=1 -Dorg.gradle.jvmargs=-Xmx1536m -Pkotlin.daemon.jvmargs=-Xmx2g :app:compilePureDebugKotlin :app:compilePureDebugJavaWithJavac :app:compilePureDebugUnitTestKotlin :app:compilePureDebugUnitTestJavaWithJavac :app:compilePureDebugAndroidTestKotlin :app:compilePureDebugAndroidTestJavaWithJavac :api:compileDebugJavaWithJavac :backend:compileDebugKotlin :backend:compileDebugJavaWithJavac :widgets:compileDebugKotlin :widgets:compileDebugJavaWithJavac'
cd ../..

```

## SonarQube — compilar e analisar
Se os bytecodes necessários ainda não existirem, compile:
```bash
cd repositorios/SeriesGuide-codeql
./gradlew --no-daemon --no-build-cache --rerun-tasks --no-parallel --max-workers=1 \
  -Dorg.gradle.jvmargs=-Xmx1536m -Pkotlin.daemon.jvmargs=-Xmx2g \
  :app:compilePureDebugKotlin :app:compilePureDebugJavaWithJavac \
  :app:compilePureDebugUnitTestKotlin :app:compilePureDebugUnitTestJavaWithJavac \
  :app:compilePureDebugAndroidTestKotlin :app:compilePureDebugAndroidTestJavaWithJavac \
  :api:compileDebugJavaWithJavac \
  :backend:compileDebugKotlin :backend:compileDebugJavaWithJavac \
  :widgets:compileDebugKotlin :widgets:compileDebugJavaWithJavac
cd ../..
```

Com o servidor ativo e `SONAR_TOKEN` definido, execute o scanner Gradle:
```bash
cd repositorios/SeriesGuide-codeql
SONAR_TOKEN="$SONAR_TOKEN" ./gradlew sonar \
  --no-daemon --no-parallel --max-workers=1 \
  -Dorg.gradle.jvmargs=-Xmx1536m \
  -Pkotlin.daemon.jvmargs=-Xmx1g \
  -Dsonar.scanner.javaOpts=-Xmx1024m \
  --console=plain
cd ../..
```

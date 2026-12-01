# AntennaPod — especificidades de extração
## Ambiente e variante
Use JDK 21, Android SDK 36 e o Gradle Wrapper do projeto. A variante é `playDebug`; o código exclusivo de `free` fica fora do escopo. Os comandos partem da raiz da pesquisa.
## CodeQL — criar a base
A captura compila fontes da variante e testes selecionados. Escolha um novo caminho de base se ela já existir.
```bash
mkdir -p resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod
cd repositorios/AntennaPod
../../ferramentas/codeql/codeql database create \
  ../../resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes \
  --language=java-kotlin \
  --command='./gradlew --no-daemon --no-build-cache --rerun-tasks assemblePlayDebug assemblePlayDebugUnitTest assembleDebugUnitTest assemblePlayDebugAndroidTest'
cd ../..
```

## SonarQube — executar a análise
Use os bytecodes de `playDebug` produzidos pela compilação e a [configuração do scanner](../metricas-estaticas/configuracoes/sonar/antennapod-master-playdebug.properties). Com `SONAR_TOKEN` e `SONAR_SCANNER` definidos, execute:
```bash
cd repositorios/AntennaPod
SONAR_TOKEN="$SONAR_TOKEN" "$SONAR_SCANNER" \
  -Dproject.settings=../../metricas-estaticas/configuracoes/sonar/antennapod-master-playdebug.properties
cd ../..
```

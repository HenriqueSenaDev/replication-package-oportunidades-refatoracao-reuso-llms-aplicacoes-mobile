# Metadados de Coleta — SeriesGuide (neon)

- **Projeto:** SeriesGuide (`repositorios/neon-SeriesGuide`)
- **Modelo:** neon (Gemini 4 Neon High)
- **Branch:** `neon/seriesguide`
- **Commit original (baseline):** `d80704ab561a411d17c9454330930281265b72b8`
- **Commit do neon:** `0af808a0cda052e8327d76525581ff07e07b66b7`
- **Data/hora da coleta:** `2026-12-04T17:09:21-03:00` a `2026-12-04T17:23:18-03:00`
- **Variante CodeQL:** `pureDebug` (módulos `app`, `api`, `backend`, `widgets`, com testes `unitTest` e `androidTest` de `app`)
- **Variante SonarQube:** `pureDebug` (código de produção; testes indexados separadamente sem métricas de complexidade)

## Versões das ferramentas

- **CodeQL CLI:** `2.27.6` (`ferramentas/codeql/codeql`)
- **SonarQube Server:** `26.11.0.134175` (`http://127.0.0.1:9000`)
- **SonarScanner for Gradle:** `7.3.1.8318` (configurado via patch não commitado em `build.gradle.kts`)
- **JDK:** OpenJDK `21.0.13.1` (Eclipse Temurin, `/home/emill/ferramentas/jdk-21`)
- **Android SDK:** `platforms;android-36`, `build-tools;36.0.0` (`/home/emill/Android/Sdk`)

## Identificadores e caminhos gerados

- **LOC CSV:** `resultados/pos-refatoracao/neon/loc-seriesguide.csv` (`Java=11047`, `Kotlin=61565`)
- **Base CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-main-puredebug-com-testes-neon`
- **BQRS CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.bqrs`
- **CSV CodeQL bruto:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.csv`
- **CSV CodeQL normalizado:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento-relativo.csv` (`1664` registros: `226` Java, `1438` Kotlin; `acoplamento_total=13958`, `acoplamento_codigo_fonte=5426`)
- **Auditoria de cobertura CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-auditoria-cobertura.txt` (`673/674` arquivos rastreados presentes no `src.zip`)
- **Chave SonarQube:** `seriesguide-main-puredebug-neon`
- **ID da tarefa Sonar (CE):** `d71d1663-b2ae-4876-b77f-aaf5893956f6` (`analysisId: 307725ff-5739-4f9b-a24a-aed78c7c83c4`, `status: SUCCESS`, `executedAt: 2026-12-04T20:22:54+0000`)
- **Saídas Sonar:**
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon-arquivos-java-kotlin.csv`
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon-resumo.json` (`java complexity=2134`, `kotlin complexity=6729`, `java+kotlin complexity=8863`)
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon-arquivos.json`
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon-execucao.json`
- **Logs:**
  - `resultados/pos-refatoracao/neon/logs/seriesguide-codeql-create.log`
  - `resultados/pos-refatoracao/neon/logs/seriesguide-sonar-scanner.log`

## Comandos executados

```bash
# 1. Verificação da worktree e LOC (antes de aplicar patch/placeholder)
git -C repositorios/neon-SeriesGuide branch --show-current
git -C repositorios/neon-SeriesGuide rev-parse HEAD
git -C repositorios/neon-SeriesGuide status --short
python3 metricas-estaticas/scripts/contar_linhas_neon.py --project SeriesGuide > resultados/pos-refatoracao/neon/loc-seriesguide.csv

# 2. Preparação sem commit (placeholder e patch Sonar com chave -neon)
cp repositorios/neon-SeriesGuide/app/google-services-template.json repositorios/neon-SeriesGuide/app/google-services.json
git -C repositorios/neon-SeriesGuide apply ../../metricas-estaticas/configuracoes/sonar/seriesguide-sonar.patch
# Editado build.gradle.kts no bloco sonar { } para sonar.projectKey="seriesguide-main-puredebug-neon" e sonar.projectName="SeriesGuide main pureDebug neon"

# 3. CodeQL — criação da base (em repositorios/neon-SeriesGuide)
../../ferramentas/codeql/codeql database create \
  ../../resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-main-puredebug-com-testes-neon \
  --language=java-kotlin --ram=1800 \
  --command='./gradlew --no-daemon --no-build-cache --rerun-tasks -Dorg.gradle.jvmargs=-Xmx1536m -Pkotlin.daemon.jvmargs=-Xmx2g :app:compilePureDebugKotlin :app:compilePureDebugJavaWithJavac :app:compilePureDebugUnitTestKotlin :app:compilePureDebugUnitTestJavaWithJavac :app:compilePureDebugAndroidTestKotlin :app:compilePureDebugAndroidTestJavaWithJavac :api:compileDebugJavaWithJavac :backend:compileDebugKotlin :backend:compileDebugJavaWithJavac :widgets:compileDebugKotlin :widgets:compileDebugJavaWithJavac'

# 4. CodeQL — consulta, decodificação, normalização e auditoria
HOME=/tmp ferramentas/codeql/codeql query run metricas-estaticas/consultas/acoplamento/acoplamento.ql \
  --database=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-main-puredebug-com-testes-neon \
  --output=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.bqrs

ferramentas/codeql/codeql bqrs decode --format=csv \
  --output=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.csv \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.bqrs

python3 metricas-estaticas/scripts/normalizar_csv_codeql.py \
  repositorios/neon-SeriesGuide \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento.csv \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento-relativo.csv

python3 metricas-estaticas/scripts/auditar_cobertura_codeql.py \
  repositorios/neon-SeriesGuide \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-main-puredebug-com-testes-neon/src.zip \
  > resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/seriesguide/seriesguide-neon-auditoria-cobertura.txt

# 5. SonarQube — scanner Gradle e exportação (em repositorios/neon-SeriesGuide)
./gradlew sonar --no-daemon -Dorg.gradle.jvmargs=-Xmx1536m -Pkotlin.daemon.jvmargs=-Xmx1g -Dsonar.scanner.javaOpts=-Xmx1024m --console=plain

python3 metricas-estaticas/scripts/exportar_resultados_sonar.py \
  --url http://127.0.0.1:9000 \
  --project-key seriesguide-main-puredebug-neon \
  --ce-task-id d71d1663-b2ae-4876-b77f-aaf5893956f6 \
  --commit 0af808a0cda052e8327d76525581ff07e07b66b7 \
  --variant pureDebug \
  --scanner-version "SonarScanner for Gradle 7.3.1.8318" \
  --log resultados/pos-refatoracao/neon/logs/seriesguide-sonar-scanner.log \
  --output-prefix resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/seriesguide/seriesguide-main-puredebug-neon \
  --note "Coleta pós-refatoração neon (Gemini 4 Neon High). Métrica Sonar restrita ao código de produção."
```

## Avisos e observações

- **Estado da worktree:** `repositorios/neon-SeriesGuide/build.gradle.kts` contém o patch `seriesguide-sonar.patch` (com chave `-neon`) e `repositorios/neon-SeriesGuide/app/google-services.json` (cópia placeholder de `google-services-template.json`), mantidos **sem commit** conforme orientação.
- **Cobertura CodeQL:** Apenas `api/src/main/java/com/battlelancer/seriesguide/api/package-info.java` não consta no `src.zip` (`673/674` arquivos presentes).
- **Avisos do Gradle / SonarScanner for Gradle:**
  - `WARNING: Using google-services.json with placeholder values, do not release this!`
  - `Unresolved imports/types have been detected during analysis.`
  - `Unable to import Android Lint report file(s)` para `app`, `backend`, `widgets` e `api` (relatórios de lint não gerados nas tarefas de compilação).
  - `Missing blame information` para arquivos modificados localmente (`build.gradle.kts` sem commit).
  - `projectMeasures.files` reporta `1058` arquivos no total do projeto Sonar (inclui XML/outros recursos indexados pelo plugin Gradle), enquanto `productionFileCount` Java+Kotlin é `645` (`107` Java + `538` Kotlin) e `testFileCount` é `35`.
- **Falhas:** Nenhuma.

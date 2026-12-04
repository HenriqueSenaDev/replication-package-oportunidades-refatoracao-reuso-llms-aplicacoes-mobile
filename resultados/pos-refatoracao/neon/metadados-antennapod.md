# Metadados de Coleta — AntennaPod (neon)

- **Projeto:** AntennaPod (`repositorios/neon-AntennaPod`)
- **Modelo:** neon (Gemini 4 Neon High)
- **Branch:** `neon/antennapod`
- **Commit original (baseline):** `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc`
- **Commit do neon:** `b5d318611039f1c6eef07241c51710e3ad08c334`
- **Data/hora da coleta:** `2026-12-04T14:43:02-03:00` a `2026-12-04T17:09:05-03:00`
- **Variante CodeQL:** `playDebug` (com testes unitários e instrumentados compilados)
- **Variante SonarQube:** `playDebug` (código de produção; testes indexados separadamente)

## Versões das ferramentas

- **CodeQL CLI:** `2.27.6` (`ferramentas/codeql/codeql`)
- **SonarQube Server:** `26.11.0.134175` (`http://127.0.0.1:9000`)
- **SonarScanner CLI:** `7.2.0.5079` (`ferramentas/sonar-scanner-7.2.0.5079-linux-x64/bin/sonar-scanner`)
- **JDK:** OpenJDK `21.0.13.1` (Eclipse Temurin, `/home/emill/ferramentas/jdk-21`)
- **Android SDK:** `platforms;android-36`, `build-tools;36.0.0` (`/home/emill/Android/Sdk`)

## Identificadores e caminhos gerados

- **LOC CSV:** `resultados/pos-refatoracao/neon/loc-antennapod.csv` (`Java=66210`, `Kotlin=897`)
- **Base CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes-neon`
- **BQRS CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.bqrs`
- **CSV CodeQL bruto:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.csv`
- **CSV CodeQL normalizado:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento-relativo.csv` (`2023` registros: `1990` Java, `33` Kotlin; `acoplamento_total=15575`, `acoplamento_codigo_fonte=7068`)
- **Auditoria de cobertura CodeQL:** `resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-auditoria-cobertura.txt` (`661/666` arquivos rastreados presentes no `src.zip`)
- **Chave SonarQube:** `antennapod-master-playdebug-neon`
- **ID da tarefa Sonar (CE):** `660a4993-da1f-4d67-b148-8e1c4f880158` (`analysisId: d119aad1-93f4-4694-a39a-c105ab71de52`, `status: SUCCESS`, `executedAt: 2026-12-04T17:59:54+0000`)
- **Configuração Sonar:** `metricas-estaticas/configuracoes/sonar/antennapod-master-playdebug-neon.properties`
- **Saídas Sonar:**
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon-arquivos-java-kotlin.csv`
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon-resumo.json` (`java complexity=11294`, `kotlin complexity=67`, `total complexity=11361`)
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon-arquivos.json`
  - `resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon-execucao.json`
- **Logs:**
  - `resultados/pos-refatoracao/neon/logs/antennapod-codeql-create.log`
  - `resultados/pos-refatoracao/neon/logs/antennapod-sonar-scanner.log`

## Comandos executados

```bash
# 1. Verificação da worktree e LOC
git -C repositorios/neon-AntennaPod branch --show-current
git -C repositorios/neon-AntennaPod rev-parse HEAD
git -C repositorios/neon-AntennaPod status --short
python3 metricas-estaticas/scripts/contar_linhas_neon.py --project AntennaPod > resultados/pos-refatoracao/neon/loc-antennapod.csv

# 2. CodeQL — criação da base (em repositorios/neon-AntennaPod)
../../ferramentas/codeql/codeql database create \
  ../../resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes-neon \
  --language=java-kotlin \
  --command='./gradlew --no-daemon --no-build-cache --rerun-tasks assemblePlayDebug assemblePlayDebugUnitTest assembleDebugUnitTest assemblePlayDebugAndroidTest'

# 3. CodeQL — consulta, decodificação, normalização e auditoria
HOME=/tmp ferramentas/codeql/codeql query run metricas-estaticas/consultas/acoplamento/acoplamento.ql \
  --database=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes-neon \
  --output=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.bqrs

ferramentas/codeql/codeql bqrs decode --format=csv \
  --output=resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.csv \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.bqrs

python3 metricas-estaticas/scripts/normalizar_csv_codeql.py \
  repositorios/neon-AntennaPod \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento.csv \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento-relativo.csv

python3 metricas-estaticas/scripts/auditar_cobertura_codeql.py \
  repositorios/neon-AntennaPod \
  resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes-neon/src.zip \
  > resultados/pos-refatoracao/neon/metricas-estaticas/code-ql/antennapod/antennapod-neon-auditoria-cobertura.txt

# 4. SonarQube — scanner e exportação (em repositorios/neon-AntennaPod)
"$SONAR_SCANNER" -Dproject.settings=../../metricas-estaticas/configuracoes/sonar/antennapod-master-playdebug-neon.properties

python3 metricas-estaticas/scripts/exportar_resultados_sonar.py \
  --url http://127.0.0.1:9000 \
  --project-key antennapod-master-playdebug-neon \
  --ce-task-id 660a4993-da1f-4d67-b148-8e1c4f880158 \
  --commit b5d318611039f1c6eef07241c51710e3ad08c334 \
  --variant playDebug \
  --scanner-version "SonarScanner CLI 7.2.0.5079" \
  --log resultados/pos-refatoracao/neon/logs/antennapod-sonar-scanner.log \
  --output-prefix resultados/pos-refatoracao/neon/metricas-estaticas/sonar-qube/antennapod/antennapod-master-playdebug-neon \
  --note "Coleta pós-refatoração neon (Gemini 4 Neon High). Test files indexed separately; Sonar source-code metrics exclude them."
```

## Avisos e observações

- **Cobertura CodeQL:** 5 arquivos rastreados ficaram fora do `src.zip` (`net/ssl/src/free/...` e 4 arquivos em `playback/cast/src/free/...`), por pertencerem exclusivamente ao flavor `free`, fora do escopo `playDebug`.
- **Avisos do SonarScanner CLI:**
  - `Missing 'sonar.java.libraries' property. You might end up with less precise analysis results.`
  - `Missing 'sonar.java.test.libraries' property. You might end up with less precise analysis results.`
  - `Unresolved imports/types have been detected during analysis. Enable DEBUG mode to see them.`
  - `Use of preview features have been detected during analysis. Enable DEBUG mode to see them.`
- **Falhas / Incidentes:** Nenhuma falha na compilação ou análise. A exportação concluiu com sucesso.

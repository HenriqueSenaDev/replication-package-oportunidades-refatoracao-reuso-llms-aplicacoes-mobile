# Resultados após refatoração — modelo `neon`

Esta pasta reúne as métricas estáticas coletadas nas worktrees refatoradas pelo modelo `neon` (Gemini 4 Neon High) seguindo o [guia de extração](../../../metricas-estaticas/GUIA_DE_EXTRACAO.md) e os documentos de [especificidades](../../../especificidades/), bem como a comparação descritiva com o baseline em [resultados/pre-refatoracao/](../../pre-refatoracao/).

Nesta rodada foram coletados **AntennaPod** e **SeriesGuide**. **Nextcloud Android** e **Signal Android** encontram-se **pendentes de coleta** (`n/d`).

[Relatórios originais Gemini 4 Neon High](../Gemini-4-Neon-High/README.md)

[Índice dos resultados](../../README.md) · [Reprodução da RQ3](../../../metricas-estaticas/scripts/rq3/README.md) · [Consolidação e limitações](../../consolidacao-rq3/rq3-limitacoes.md)

Este diretório contém as métricas e comparações do Gemini, identificado como Neon nos artefatos de coleta.

## Commits analisados

O [piloto da RQ3 no AntennaPod](comparacao/rq3/antennapod/relatorio.md) documenta a comparação local dos arquivos e tipos alterados, com CSVs e auditorias de correspondência.

A [análise da RQ3 no SeriesGuide](comparacao/rq3/seriesguide/relatorio.md) inclui a auditoria de scripts Gradle sem medição e a cobertura dos arquivos alterados.

| Projeto | Branch (`neon`) | Commit original | Commit `neon` | Status da coleta |
| --- | --- | --- | --- | --- |
| AntennaPod | `neon/antennapod` | `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc` | `b5d318611039f1c6eef07241c51710e3ad08c334` | Coletado |
| SeriesGuide | `neon/seriesguide` | `d80704ab561a411d17c9454330930281265b72b8` | `0af808a0cda052e8327d76525581ff07e07b66b7` | Coletado |
| Nextcloud Android | `neon/nextcloud` | `846e22f76c10b2b156c5f9f3145d8643b85dbc79` | `de76641cfa96ac78f624f62b892531b2879ff00f` | Pendente de coleta |
| Signal Android | `neon/signal` | `2dd57038758b7630c028dcfd5eaf4e27acc0b11a` | `88e33e9d302c491764852a77d1866f5cb8d7a07e` | Pendente de coleta |

## Versões das ferramentas

- **CodeQL CLI:** `2.27.6`
- **SonarQube Community Build:** `26.11.0.134175`
- **SonarScanner CLI:** `7.2.0.5079` (AntennaPod)
- **SonarScanner for Gradle:** `7.3.1.8318` (SeriesGuide)
- **JDK:** OpenJDK `21.0.13.1`
- **LOC:** Python 3 com Pygments `2.19.2` (o baseline no [README.md](../../../README.md) utilizou Pygments `2.17.2` com a mesma lógica léxica)

## Tabela comparativa por projeto e linguagem

Os valores abaixo foram extraídos e conferidos por segunda via pelo script [comparar_neon.py](../../../metricas-estaticas/scripts/comparar_neon.py), disponível integralmente em [comparacao/comparacao-neon.csv](comparacao/comparacao-neon.csv) e [comparacao/comparacao-neon.md](comparacao/comparacao-neon.md).

| Projeto | Métrica | Linguagem | Antes | Depois | Diferença | % |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| AntennaPod | LOC | Java | 67.006 | 66.210 | -796 | -1.19% |
| AntennaPod | LOC | Kotlin | 926 | 897 | -29 | -3.13% |
| AntennaPod | Complexidade ciclomática (Sonar) | Java | 11.344 | 11.294 | -50 | -0.44% |
| AntennaPod | Complexidade ciclomática (Sonar) | Kotlin | 65 | 67 | +2 | +3.08% |
| AntennaPod | Tipos de origem (CodeQL) | Java | 1.968 | 1.990 | +22 | +1.12% |
| AntennaPod | Tipos de origem (CodeQL) | Kotlin | 30 | 33 | +3 | +10.00% |
| AntennaPod | Acoplamento total (CodeQL) | Java | 15.445 | 15.356 | -89 | -0.58% |
| AntennaPod | Acoplamento total (CodeQL) | Kotlin | 204 | 219 | +15 | +7.35% |
| AntennaPod | Acoplamento a código-fonte (CodeQL) | Java | 6.990 | 7.015 | +25 | +0.36% |
| AntennaPod | Acoplamento a código-fonte (CodeQL) | Kotlin | 49 | 53 | +4 | +8.16% |
| SeriesGuide | LOC | Java | 11.047 | 11.047 | 0 | +0.00% |
| SeriesGuide | LOC | Kotlin | 61.894 | 61.565 | -329 | -0.53% |
| SeriesGuide | Complexidade ciclomática (Sonar) | Java | 2.134 | 2.134 | 0 | +0.00% |
| SeriesGuide | Complexidade ciclomática (Sonar) | Kotlin | 6.818 | 6.729 | -89 | -1.31% |
| SeriesGuide | Tipos de origem (CodeQL) | Java | 226 | 226 | 0 | +0.00% |
| SeriesGuide | Tipos de origem (CodeQL) | Kotlin | 1.420 | 1.438 | +18 | +1.27% |
| SeriesGuide | Acoplamento total (CodeQL) | Java | 1.554 | 1.554 | 0 | +0.00% |
| SeriesGuide | Acoplamento total (CodeQL) | Kotlin | 12.425 | 12.404 | -21 | -0.17% |
| SeriesGuide | Acoplamento a código-fonte (CodeQL) | Java | 422 | 422 | 0 | +0.00% |
| SeriesGuide | Acoplamento a código-fonte (CodeQL) | Kotlin | 5.052 | 5.004 | -48 | -0.95% |
| Nextcloud Android | LOC / Sonar / CodeQL | Java / Kotlin | — | Pendente de coleta (`n/d`) | Pendente de coleta (`n/d`) | Pendente de coleta (`n/d`) |
| Signal Android | LOC / Sonar / CodeQL | Java / Kotlin | — | Pendente de coleta (`n/d`) | Pendente de coleta (`n/d`) | Pendente de coleta (`n/d`) |

## Índice de arquivos

- **Comparação consolidada:** [comparacao/comparacao-neon.csv](comparacao/comparacao-neon.csv) e [comparacao/comparacao-neon.md](comparacao/comparacao-neon.md)
- **LOC:** [loc-antennapod.csv](loc-antennapod.csv) e [loc-seriesguide.csv](loc-seriesguide.csv)
- **Metadados de execução:** [metadados-antennapod.md](metadados-antennapod.md) e [metadados-seriesguide.md](metadados-seriesguide.md)
- **SonarQube (`metricas-estaticas/sonar-qube/`):**
  - AntennaPod (`antennapod/`): `antennapod-master-playdebug-neon-arquivos-java-kotlin.csv`, `antennapod-master-playdebug-neon-resumo.json`, `antennapod-master-playdebug-neon-arquivos.json`, `antennapod-master-playdebug-neon-execucao.json`
  - SeriesGuide (`seriesguide/`): `seriesguide-main-puredebug-neon-arquivos-java-kotlin.csv`, `seriesguide-main-puredebug-neon-resumo.json`, `seriesguide-main-puredebug-neon-arquivos.json`, `seriesguide-main-puredebug-neon-execucao.json`
- **CodeQL (`metricas-estaticas/code-ql/`):**
  - AntennaPod (`antennapod/`): [antennapod-neon-acoplamento-relativo.csv](metricas-estaticas/code-ql/antennapod/antennapod-neon-acoplamento-relativo.csv) e [antennapod-neon-auditoria-cobertura.txt](metricas-estaticas/code-ql/antennapod/antennapod-neon-auditoria-cobertura.txt)
  - SeriesGuide (`seriesguide/`): [seriesguide-neon-acoplamento-relativo.csv](metricas-estaticas/code-ql/seriesguide/seriesguide-neon-acoplamento-relativo.csv) e [seriesguide-neon-auditoria-cobertura.txt](metricas-estaticas/code-ql/seriesguide/seriesguide-neon-auditoria-cobertura.txt)
  - Bases CodeQL, arquivos `.bqrs`, CSVs brutos com caminhos absolutos e logs de execução (`logs/`) são artefatos locais de grande porte e não devem ser versionados.
- **Relatórios das refatorações:** disponíveis em [Gemini-4-Neon-High/relatorios/](../Gemini-4-Neon-High/relatorios/) (além dos links de pull request em [Gemini-4-Neon-High/README.md](../Gemini-4-Neon-High/README.md)):
  - AntennaPod: [Relatório neon-AntennaPod.pdf](../Gemini-4-Neon-High/relatorios/Relatório%20neon-AntennaPod.pdf)
  - SeriesGuide: [Relatório neon-SeriesGuide.pdf](../Gemini-4-Neon-High/relatorios/Relatório%20neon-SeriesGuide.pdf)
  - Nextcloud Android: [Relatório neon nextcloud android.pdf](../Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon%20nextcloud%20android.pdf)
  - Signal Android: [Relatório neon Signal-Android.pdf](../Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon%20Signal-Android.pdf)

## Limitações e escopo

- **Escopo entre ferramentas:** o SonarQube mede apenas código de produção; os testes são excluídos das métricas de complexidade. A extração CodeQL inclui as fontes de produção e de teste compiladas pelas tarefas selecionadas.
- **Interpretação do acoplamento CodeQL:** as somas de acoplamento agregam contagens por tipo de origem (`RefType`), e não pares únicos de tipos; portanto, um mesmo destino pode ser contado em vários tipos de origem.
- **Variantes distintas entre SonarQube e CodeQL:** no Nextcloud Android, o SonarQube analisa `genericRelease` e o CodeQL captura `genericDebug` (conforme [especificidades/nextcloud.md](../../../especificidades/nextcloud.md)); no Signal Android, o SonarQube analisa `playProdRelease` e o CodeQL captura `playProdDebug` (conforme [especificidades/signal.md](../../../especificidades/signal.md)), enquanto AntennaPod usa `playDebug` e SeriesGuide usa `pureDebug` em ambas as ferramentas.
- **Sub-build `wire-handler/lib` do Signal Android:** esse sub-build não está incluído na captura principal do CodeQL (no baseline foi registrado em suplemento separado).
- **Métricas pendentes de coleta:** Nextcloud Android e Signal Android permanecem **pendentes de coleta** (`n/d`) nesta etapa, sem tentativa de build até o momento.
- **Validação das refatorações:** durante a fase de geração de código pelo agente de refatoração (`neon`), o código produzido não foi compilado nem testado; a compilação para extração ocorreu apenas nesta etapa de coleta (AntennaPod e SeriesGuide compilaram sem erros).
- **Neutralidade interpretativa:** variações observadas em LOC, complexidade ciclomática ou acoplamento descrevem apenas propriedades estruturais do código e não demonstram aumento de reúso nem melhoria de design. A classificação e avaliação qualitativa das refatorações são tratadas à parte.
- **Observações de reprodutibilidade:**
  - A contagem de LOC do `neon` usou Pygments `2.19.2`, enquanto o baseline registrado no [README.md](../../../README.md) utilizou Pygments `2.17.2`.
  - Os CSVs Sonar gerados nesta rodada incluem a coluna `files` além das colunas do baseline; isso não altera as somas de `complexity`.
  - Em `seriesguide-main-puredebug-neon-execucao.json`, o campo `scannerCommand` foi gerado pelo template CLI de `exportar_resultados_sonar.py`, embora a análise tenha sido executada via `SonarScanner for Gradle 7.3.1.8318` (`./gradlew sonar`).
  - A pasta `resultados/pos-refatoracao/neon/` coexiste com [resultados/pos-refatoracao/Gemini-4-Neon-High/](../Gemini-4-Neon-High/README.md), que indexa os commits e PRs nos forks.

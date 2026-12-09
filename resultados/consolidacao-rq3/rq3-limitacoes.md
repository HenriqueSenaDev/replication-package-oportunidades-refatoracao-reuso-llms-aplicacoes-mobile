# RQ3 — Escopo, cobertura e limitações

## Validação e situação da evidência

Foram verificadas dez combinações modelo–aplicativo e 30 linhas de métricas. Os deltas por unidade foram recalculados como pós menos pré a partir de `arquivos.csv` e `tipos.csv`. A validação conferiu os totais de pares, direções, deltas líquidos, somas positivas e negativas e somas de magnitudes contra cada `resumo.csv`. As contagens por status também coincidiram com `status.csv`. Para Claude/Nextcloud e Claude/Signal, os CSVs detalhados e a auditoria são compartilhados e foram filtrados por aplicativo.

| Situação | Uso na análise descritiva |
| --- | --- |
| Claude validado | Quatro aplicativos com as três métricas. Usar os pares elegíveis, observando as diferenças de cobertura e escopo descritas abaixo. |
| Gemini disponível | AntennaPod e SeriesGuide com as três métricas. Usar nos aplicativos observados, com os respectivos denominadores e exclusões. |
| GPT verificado | Complexidade SonarQube verificada nos quatro aplicativos. |
| GPT provisório | Oito linhas de acoplamento. Apresentar separadamente ou marcar explicitamente como provisórias. A cobertura local por caminho é verificável, mas a cadeia de proveniência pós CodeQL está incompleta. |
| Gemini pendente | Nextcloud e Signal sem métricas pós disponíveis nesta consolidação. Contagens, proporções e deltas ficam em branco. No Nextcloud, a tentativa SonarQube original foi interrompida por erro de compilação Java. |

No GPT, a captura pós do AntennaPod tem evidência indireta de `playDebug`, sem vínculo conclusivo entre CSV, checkout, base, tarefas e consulta. Para SeriesGuide, Nextcloud e Signal, os registros de teste nos CSVs demonstram o conteúdo exportado. A variante CodeQL pós e a execução que originou cada CSV continuam sem confirmação independente. A confirmação requer vincular o commit exato, a versão da ferramenta e da consulta, as tarefas e variantes efetivas, a base e o arquivo de fontes aos resultados exportados. [Auditoria GPT](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/proveniencia-codeql.md) · [Parecer GPT incluindo Signal](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/signal/relatorio.md)

## Arquivos adicionados e removidos

As colunas de complexidade de adição e remoção referem-se à medição disponível no lado correspondente. Elas ficam fora dos deltas pareados. Um traço indica que o grupo está vazio. O zero observado no arquivo adicionado do Claude/Signal é uma medição.

| Modelo | Aplicativo | Modificados | Adicionados | Complexidade das adições no pós | Removidos | Complexidade das remoções no pré |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Claude | AntennaPod | 31 | 4 | 33 | 0 | — |
| Claude | SeriesGuide | 35 | 8 | 38 | 2 | 2 |
| Claude | Nextcloud | 33 | 5 | 22 | 0 | — |
| Claude | Signal | 53 | 1 | 0 | 0 | — |
| Gemini | AntennaPod | 86 | 20 | 167 | 0 | — |
| Gemini | SeriesGuide | 67 | 7 | 69 | 0 | — |
| GPT | AntennaPod | 17 | 3 | 14 | 0 | — |
| GPT | SeriesGuide | 17 | 3 | 6 | 0 | — |
| GPT | Nextcloud | 17 | 3 | 9 | 0 | — |
| GPT | Signal | 27 | 4 | 17 | 0 | — |

## Cobertura e correspondência

Nos dez recortes publicados, todos os caminhos Java/Kotlin existentes em cada revisão do diff tiveram medições SonarQube e registros no respectivo CSV CodeQL. Isso documenta cobertura por caminho no recorte. A presença de um caminho no CSV não garante que todos os seus tipos tenham sido extraídos ou pareados. Os scripts Gradle `.kts` do SeriesGuide sem complexidade permanecem fora dos pares.

| Modelo | Aplicativo | Caminhos cobertos CodeQL pré | Caminhos cobertos CodeQL pós | Registros com correspondência ambígua | Registros sem âncora | Outros registros sem par confiável |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Claude | AntennaPod | 31/31 | 35/35 | 0 | 0 | 8 |
| Claude | SeriesGuide | 37/37 | 43/43 | 0 | 0 | 22 |
| Claude | Nextcloud | 33/33 | 38/38 | 0 | 0 | 5 |
| Claude | Signal | 53/53 | 54/54 | 0 | 168 | 2 |
| Gemini | AntennaPod | 86/86 | 106/106 | 119 | 7 | 99 |
| Gemini | SeriesGuide | 67/67 | 74/74 | 0 | 6 | 30 |
| GPT | AntennaPod | 17/17 | 20/20 | 0 | 0 | 3 |
| GPT | SeriesGuide | 17/17 | 20/20 | 0 | 0 | 6 |
| GPT | Nextcloud | 17/17 | 20/20 | 0 | 0 | 7 |
| GPT | Signal | 27/27 | 31/31 | 0 | 0 | 11 |

As três últimas colunas contam registros somados entre revisões, de acordo com as categorias do `status.csv`. Um registro sem par não identifica necessariamente um tipo adicionado ou removido. Os 168 registros Claude/Signal sem âncora incluem 84 por revisão e não podem ser lidos como 168 tipos distintos. No Gemini/SeriesGuide, a auditoria também registra a declaração nomeada `AutoBackupTask` sem vínculo inequívoco nas duas revisões. A diferença no número de registros excluídos pode alterar o perfil dos pares observados.

## Escopo CodeQL no Signal

Claude/Signal usa a captura principal e o suplemento `wire-handler/lib` no pré e no pós. GPT/Signal usa apenas as exportações principais dos dois lados. O suplemento GPT pós não foi localizado. Os caminhos de origem do suplemento ficam fora do diff local, o que evita uma exclusão direta de pares elegíveis por caminho. Isso não demonstra equivalência da extração nem permite confrontar os agregados globais dos dois modelos. O acoplamento do GPT/Signal permanece provisório por proveniência da captura principal, além da diferença de escopo integrado. [Auditoria local do Claude](../pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas/auditoria-rq3/README.md) · [Decisão de escopo do GPT](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/signal/relatorio.md)

## Uso das tabelas

`rq3-consolidado.csv` tem uma linha por modelo, aplicativo e métrica, com o caminho da fonte relativa à raiz do pacote. `rq3-proporcoes.csv` registra uma linha por direção, com numerador, denominador e percentual em escala 0–100, usando ponto decimal. Os percentuais resultam de contagem dividida pelo número de pares da mesma combinação. Uma redução de 0% em um conjunto observado difere de um conjunto pendente, que fica em branco. O conjunto observado depende do diff de cada modelo e dos critérios de correspondência. As proporções descrevem esse conjunto e não estimam um efeito causal ou um desempenho geral do modelo.

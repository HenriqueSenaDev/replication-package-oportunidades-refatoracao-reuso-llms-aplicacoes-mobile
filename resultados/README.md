# Resultados da pesquisa

Este índice reúne os dados antes e depois das refatorações de AntennaPod, SeriesGuide, Nextcloud Android e Signal Android. Os commits de referência e os procedimentos estão no [README principal](../README.md), no [referencial de reúso](../llms/REFERENCIAL_REUSO_SOFTWARE.md), no [prompt de refatoração](../llms/PROMPT_REFATORACAO.md) e nas [especificidades dos aplicativos](../especificidades/).

## Resultados por questão de pesquisa

- **RQ1 e RQ2.** [Matriz inicial e protocolo de avaliação independente](avaliacao-rq1-rq2/README.md) · [Evidências dos 12 casos do piloto](avaliacao-rq1-rq2/piloto/evidencias/README.md). A matriz registra intervenções declaradas e a auditoria estrutural. As fichas são destinadas às decisões dos avaliadores.
- **RQ3.** [Tabela consolidada](consolidacao-rq3/rq3-consolidado.csv) · [Proporções e denominadores](consolidacao-rq3/rq3-proporcoes.csv) · [Limitações](consolidacao-rq3/rq3-limitacoes.md) · [Discussão preliminar](consolidacao-rq3/rq3-discussao-preliminar.md). A consolidação cobre dez combinações modelo–aplicativo, mantém o acoplamento do GPT como provisório e registra as duas combinações Gemini pendentes.

## Resultados após as refatorações

| Modelo | Commits e relatórios | Métricas e comparações |
| --- | --- | --- |
| Claude Opus 5.5 | [Índice Claude](pos-refatoracao/CLAUDE-OPUS-5.5/README.md) | [Métricas](pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas/) · [RQ3](pos-refatoracao/CLAUDE-OPUS-5.5/comparacao/rq3/) |
| GPT-6.1 Sol Extra High | [Índice GPT](pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/README.md) | [Métricas](pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/metricas-estaticas/) · [RQ3](pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/) |
| Gemini 4 Neon High | [Relatórios originais em `Gemini-4-Neon-High/`](pos-refatoracao/Gemini-4-Neon-High/README.md) | [Métricas e comparações em `neon/`](pos-refatoracao/neon/README.md) |

Use o [guia de extração](../metricas-estaticas/GUIA_DE_EXTRACAO.md) para consultar variantes e escopos de coleta. As [instruções da RQ3](../metricas-estaticas/scripts/rq3/README.md) descrevem a reprodução dos recortes com os dados disponíveis.

## Métricas antes das refatorações

| Projeto | Complexidade ciclomática Java | Complexidade ciclomática Kotlin | Registros CodeQL Java | Registros CodeQL Kotlin |
| --- | ---: | ---: | ---: | ---: |
| AntennaPod | 11.344 | 65 | 1.968 | 30 |
| SeriesGuide | 2.134 | 6.818 | 226 | 1.420 |
| Nextcloud Android | 4.334 | 12.596 | 442 | 2.295 |
| Signal Android | 32.133 | 57.780 | 6.123 | 15.710 |

Os valores de complexidade são somas SonarQube para os arquivos de produção incluídos. Os registros CodeQL correspondem às linhas retornadas pela consulta, inclusive fontes de teste compiladas, e não são necessariamente tipos únicos. As variantes e os escopos não são idênticos entre ferramentas; consulte as [especificidades dos projetos](../especificidades/) antes de comparar os números.

- `pre-refatoracao/metricas-estaticas/sonar-qube/`: CSVs, resumos JSON, metadados de execução e componentes completos, organizados por projeto.
- `pre-refatoracao/metricas-estaticas/code-ql/`: CSVs por tipo, organizados por projeto. Arquivos terminados em `-relativo.csv` usam caminhos relativos ao clone; no Signal, o CSV `-relativo-com-wire-handler.csv` é o resultado integrado usado atualmente. As bases CodeQL, arquivos BQRS e CSVs brutos com caminhos absolutos são locais e ignorados pelo Git.

No Signal, os registros de `wire-handler/lib` vieram de uma captura suplementar. A captura unificada está pendente no caderno da pesquisa.

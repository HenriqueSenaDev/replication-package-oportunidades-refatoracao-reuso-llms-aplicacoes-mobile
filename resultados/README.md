# Resultados da pesquisa

Esta pasta reúne os resultados dos projetos antes e depois das refatorações.

Os resultados das refatorações estão organizados por modelo em [pos-refatoracao/](pos-refatoracao/).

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

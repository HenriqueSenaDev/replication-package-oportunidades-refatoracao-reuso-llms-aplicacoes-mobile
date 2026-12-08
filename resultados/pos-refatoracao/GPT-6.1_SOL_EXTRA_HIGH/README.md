# Resultados das refatorações — GPT-6.1 Sol Extra High

Cada commit reúne as alterações realizadas no projeto e o relatório produzido pelo agente. Os links apontam para commits específicos nos respectivos forks.

| Projeto | Commit após refatoração | Relatório |
| --- | --- | --- |
| AntennaPod | [`dc30b2467fec59762816e2a8260814b151e89453`](https://github.com/HenriqueSenaDev/AntennaPod/commit/dc30b2467fec59762816e2a8260814b151e89453) | [Relatório](https://github.com/HenriqueSenaDev/AntennaPod/blob/dc30b2467fec59762816e2a8260814b151e89453/RELATORIO_REFATORACAO.md) |
| SeriesGuide | [`0a30992282897243bbc873e5e57a62c66e0ca3ca`](https://github.com/HenriqueSenaDev/SeriesGuide/commit/0a30992282897243bbc873e5e57a62c66e0ca3ca) | [Relatório](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/RELATORIO_REFATORACAO.md) |
| Nextcloud Android | [`289da3da2c34a1f9dd1f0e974401ca11777c774f`](https://github.com/HenriqueSenaDev/android/commit/289da3da2c34a1f9dd1f0e974401ca11777c774f) | [Relatório](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/RELATORIO_REFATORACAO.md) |
| Signal Android | [`2db9c3324019c24da474f5fb9035e4206e8813ed`](https://github.com/HenriqueSenaDev/Signal-Android/commit/2db9c3324019c24da474f5fb9035e4206e8813ed) | [Relatório](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/RELATORIO_REFATORACAO.md) |

Durante as execuções, os agentes não compilaram os projetos nem executaram testes ou ferramentas de métricas.

As métricas extraídas posteriormente estão em [metricas-estaticas/](metricas-estaticas/), separadas por ferramenta e projeto. Os CSVs de acoplamento com caminhos relativos, a auditoria de cobertura e as exportações SonarQube podem ser versionados. As bases CodeQL completas, os arquivos BQRS e os CSVs com caminhos absolutos permanecem locais e são ignorados pelo Git.

## Análise local da RQ3

Os recortes por arquivo e tipo estão disponíveis para [AntennaPod](comparacao/rq3/antennapod/relatorio.md), [SeriesGuide](comparacao/rq3/seriesguide/relatorio.md), [Nextcloud Android](comparacao/rq3/nextcloud/relatorio.md) e [Signal Android](comparacao/rq3/signal/relatorio.md). O acoplamento CodeQL permanece provisório. Consulte a [auditoria de proveniência](comparacao/rq3/proveniencia-codeql.md) para os limites da captura pós-refatoração.

[Índice dos resultados](../../README.md) · [Reprodução da RQ3](../../../metricas-estaticas/scripts/rq3/README.md) · [Consolidação e limitações](../../consolidacao-rq3/rq3-limitacoes.md)

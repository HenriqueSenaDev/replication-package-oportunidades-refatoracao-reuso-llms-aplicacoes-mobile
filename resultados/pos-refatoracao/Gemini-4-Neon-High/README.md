# Resultados das refatorações — Gemini 4 Neon High

Cada commit reúne as alterações realizadas no projeto. As descrições dos pull requests nos respectivos forks registram os relatórios completos de AntennaPod e SeriesGuide e resumos das alterações de Nextcloud Android e Signal Android. Os pull requests comparam a branch de refatoração com `base-original`.

| Projeto | Commit após refatoração | Pull Request / Relatório |
| --- | --- | --- |
| AntennaPod | [`b5d318611039f1c6eef07241c51710e3ad08c334`](https://github.com/Emilly-Pinheiro/AntennaPod/commit/b5d318611039f1c6eef07241c51710e3ad08c334) | [PR #1](https://github.com/Emilly-Pinheiro/AntennaPod/pull/1) |
| SeriesGuide | [`0af808a0cda052e8327d76525581ff07e07b66b7`](https://github.com/Emilly-Pinheiro/SeriesGuide/commit/0af808a0cda052e8327d76525581ff07e07b66b7) | [PR #1](https://github.com/Emilly-Pinheiro/SeriesGuide/pull/1) |
| Nextcloud Android | [`de76641cfa96ac78f624f62b892531b2879ff00f`](https://github.com/Emilly-Pinheiro/android/commit/de76641cfa96ac78f624f62b892531b2879ff00f) | [PR #1](https://github.com/Emilly-Pinheiro/android/pull/1) |
| Signal Android | [`88e33e9d302c491764852a77d1866f5cb8d7a07e`](https://github.com/Emilly-Pinheiro/Signal-Android/commit/88e33e9d302c491764852a77d1866f5cb8d7a07e) | [PR #1](https://github.com/Emilly-Pinheiro/Signal-Android/pull/1) |

Durante as execuções, os agentes não compilaram os projetos nem executaram testes ou ferramentas de métricas.

As [métricas estáticas](metricas-estaticas/) de AntennaPod e SeriesGuide estão organizadas por projeto e ferramenta.

No SeriesGuide, o campo `scannerCommand` no JSON de execução foi preenchido pelo modelo do script de exportação; a análise foi realizada com SonarScanner for Gradle. Os CSVs Sonar desta coleta incluem a coluna `files` além das presentes no baseline.

As versões refatoradas do **Nextcloud Android** e do **Signal Android** apresentaram erros de compilação nas alterações produzidas pelo agente. Por isso, as tentativas de criar as bases CodeQL falharam e não produziram métricas válidas. As análises SonarQube também não foram realizadas, pois o procedimento adotado requer a compilação das fontes Java. Assim, as métricas estáticas pós-refatoração desses dois projetos não foram obtidas.


## Avaliação das refatorações

Os [CSVs da revisão por inspeção](avaliacao_humana/) seguem o [guia de avaliação](../../avaliacao-humana/README.md).
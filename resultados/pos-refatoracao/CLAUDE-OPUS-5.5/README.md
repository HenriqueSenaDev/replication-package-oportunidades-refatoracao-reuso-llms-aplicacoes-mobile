# Resultados das refatorações — Claude Opus 5.5

Os relatórios produzidos pelo agente estão nos respectivos forks, em arquivos `RELATORIO_REFATORACAO.md` incluídos nos commits das refatorações. A tabela aponta para cada commit e relatório.

| Projeto | Commit após refatoração | Relatório |
| --- | --- | --- |
| AntennaPod | [`58359170bfebf7dce0dc325f732c6a922491c07b`](https://github.com/Layssaoliveira26/AntennaPod/commit/58359170bfebf7dce0dc325f732c6a922491c07b) | [Relatório](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/RELATORIO_REFATORACAO.md) |
| SeriesGuide | [`a93b9cd3020300b029ee7f8087dd570aaf6cea6f`](https://github.com/Layssaoliveira26/SeriesGuide/commit/a93b9cd3020300b029ee7f8087dd570aaf6cea6f) | [Relatório](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/RELATORIO_REFATORACAO.md) |
| Nextcloud Android | [`d3432835b10a2a597989d7dc67b57611c3eb0ca7`](https://github.com/Layssaoliveira26/android/commit/d3432835b10a2a597989d7dc67b57611c3eb0ca7) | [Relatório](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/RELATORIO_REFATORACAO.md) |
| Signal Android | [`2404e3769584de985a6e17e17c6ad8529daf9e2d`](https://github.com/Layssaoliveira26/Signal-Android/commit/2404e3769584de985a6e17e17c6ad8529daf9e2d) | [Relatório](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/RELATORIO_REFATORACAO.md) |

Durante as execuções, os agentes não compilaram os projetos nem executaram testes ou ferramentas de métricas.

## Métricas estáticas pós-refatoração

Métricas extraídas para **AntennaPod** e **SeriesGuide** seguindo o [GUIA_DE_EXTRACAO.md](../../../metricas-estaticas/GUIA_DE_EXTRACAO.md), com as mesmas variantes, tarefas Gradle, consultas e scripts da coleta pré-refatoração.

As métricas de **Nextcloud Android** e **Signal Android** estão em [`metricas-estaticas/`](metricas-estaticas/), separadas por ferramenta e projeto. A captura CodeQL do Signal inclui um suplemento separado para `wire-handler/lib`, além do resultado principal e do resultado integrado. Durante a captura CodeQL do Nextcloud, a tarefa Gradle de testes unitários executou testes.

Arquivos gerados em [`metricas-estaticas/`](metricas-estaticas/):

- CodeQL: [`code-ql/antennapod/`](metricas-estaticas/code-ql/antennapod/) e [`code-ql/seriesguide/`](metricas-estaticas/code-ql/seriesguide/) (CSV de acoplamento relativo normalizado; a auditoria de cobertura e o log da compilação ficam apenas locais).
- SonarQube: [`sonar-qube/antennapod/`](metricas-estaticas/sonar-qube/antennapod/) e [`sonar-qube/seriesguide/`](metricas-estaticas/sonar-qube/seriesguide/) (resumo, métricas por arquivo e execução; o log do scanner fica apenas local).

### CodeQL — acoplamento (pré → pós)

| Projeto | Linguagem | Registros | Acoplamento total | Acoplamento com código-fonte |
| --- | --- | --- | --- | --- |
| AntennaPod | Java | 1968 → 1970 | 15445 → 15405 | 6990 → 6991 |
| AntennaPod | Kotlin | 30 → 30 | 204 → 204 | 49 → 49 |
| SeriesGuide | Java | 226 → 226 | 1554 → 1554 | 422 → 422 |
| SeriesGuide | Kotlin | 1420 → 1438 | 12425 → 12464 | 5052 → 5061 |

### SonarQube — código de produção (pré → pós)

| Projeto | Linguagem | Arquivos | ncloc | Funções | Classes | Complexidade ciclomática |
| --- | --- | --- | --- | --- | --- | --- |
| AntennaPod | Java | 537 → 541 (+4) | 56642 → 56393 (-249) | 4150 → 4134 (-16) | 661 → 665 (+4) | 11344 → 11300 (-44) |
| AntennaPod | Kotlin | 14 → 14 | 926 → 926 | 24 → 24 | 13 → 13 | 65 → 65 |
| SeriesGuide | Java | 107 → 107 | 10913 → 10913 | 1358 → 1358 | 207 → 207 | 2134 → 2134 |
| SeriesGuide | Kotlin | 531 → 537 (+6) | 57559 → 57301 (-258) | 2819 → 2825 (+6) | 888 → 893 (+5) | 6818 → 6782 (-36) |

### Observações do ambiente de extração

- Ambos os projetos refatorados compilaram com sucesso (código de produção e de testes) durante a captura do CodeQL; os testes não foram executados.
- Ambiente: Windows 10, JDK 21.0.13, Android SDK (platform 36), CodeQL 2.27.6, SonarScanner CLI 7.2.0.5079 (AntennaPod) e SonarScanner for Gradle (SeriesGuide, com `seriesguide-sonar.patch`).
- O SonarQube 26.11.0.134175 foi executado de forma nativa (distribuição zip, `127.0.0.1:9000`), sem Docker. As chaves de projeto foram `antennapod-pos-claude-opus-5.5-playdebug` e `seriesguide-pos-claude-opus-5.5-puredebug`. A exportação usou um User Token.
- O CodeQL foi executado a partir de uma unidade `subst R:` que aponta para a raiz do repositório, para contornar o limite de caminho do tracer no Windows, e com `--max-workers=2` por limite de memória da máquina.
- No SeriesGuide, o CSV bruto do CodeQL tinha caminhos com prefixo `R:/`. Antes de rodar o script de normalização, sem alterá-lo, esse prefixo foi substituído pelo caminho real do repositório.
- Cobertura CodeQL: no AntennaPod ficaram de fora apenas os arquivos do flavor `free`, que não pertence à variante `playDebug`. No SeriesGuide ficou de fora apenas `api/.../package-info.java`.
- Os avisos do Sonar são os mesmos da coleta pré-refatoração (bibliotecas Java ausentes, imports não resolvidos, recursos de preview).

A revisão por inspeção das 40 refatorações relatadas está em [avaliacao_humana/](avaliacao_humana/), com um CSV por projeto.

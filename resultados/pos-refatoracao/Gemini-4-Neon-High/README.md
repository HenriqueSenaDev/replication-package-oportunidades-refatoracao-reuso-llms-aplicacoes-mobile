# Resultados das refatorações — Gemini 4 Neon High

Cada commit reúne as alterações realizadas no projeto, e cada pull request nos respectivos forks (comparando a branch de refatoração com `base-original`) registra o relatório ou resumo das alterações. Os links apontam para commits e pull requests específicos nos respectivos forks.

| Projeto | Commit após refatoração | Pull Request / Relatório |
| --- | --- | --- |
| AntennaPod | [`b5d318611039f1c6eef07241c51710e3ad08c334`](https://github.com/Emilly-Pinheiro/AntennaPod/commit/b5d318611039f1c6eef07241c51710e3ad08c334) | [PR #1](https://github.com/Emilly-Pinheiro/AntennaPod/pull/1) · [PDF](relatorios/Relat%C3%B3rio%20neon-AntennaPod.pdf) |
| SeriesGuide | [`0af808a0cda052e8327d76525581ff07e07b66b7`](https://github.com/Emilly-Pinheiro/SeriesGuide/commit/0af808a0cda052e8327d76525581ff07e07b66b7) | [PR #1](https://github.com/Emilly-Pinheiro/SeriesGuide/pull/1) · [PDF](relatorios/Relat%C3%B3rio%20neon-SeriesGuide.pdf) |
| Nextcloud Android | [`de76641cfa96ac78f624f62b892531b2879ff00f`](https://github.com/Emilly-Pinheiro/android/commit/de76641cfa96ac78f624f62b892531b2879ff00f) | [PR #1](https://github.com/Emilly-Pinheiro/android/pull/1) · [PDF](relatorios/Relat%C3%B3rio%20neon%20nextcloud%20android.pdf) |
| Signal Android | [`88e33e9d302c491764852a77d1866f5cb8d7a07e`](https://github.com/Emilly-Pinheiro/Signal-Android/commit/88e33e9d302c491764852a77d1866f5cb8d7a07e) | [PR #1](https://github.com/Emilly-Pinheiro/Signal-Android/pull/1) · [PDF](relatorios/Relat%C3%B3rio%20neon%20Signal-Android.pdf) |

Durante as execuções, os agentes não compilaram os projetos nem executaram testes ou ferramentas de métricas.

## Métricas, limites e reprodução

Este diretório reúne os relatórios originais. O diretório [`neon/`](../neon/README.md) reúne as métricas e comparações disponíveis, incluindo a RQ3 de AntennaPod e SeriesGuide. A consolidação mantém Gemini/Nextcloud e Gemini/Signal como pendentes. A tentativa de compilação do Nextcloud está documentada no [extrato técnico](falha-compilacao-nextcloud-r14.md).

Os PDFs históricos de Nextcloud e Signal com nomes hifenizados registravam no cabeçalho o aplicativo SeriesGuide e o SHA `0af808a0cda052e8327d76525581ff07e07b66b7`. Permanecem recuperáveis no commit `2d1f5f8` desse pacote. Os links acima apontam para os documentos identificados pelos SHAs de cada aplicativo.

[Índice dos resultados](../../README.md) · [Reprodução da RQ3](../../../metricas-estaticas/scripts/rq3/README.md) · [Consolidação e limitações](../../consolidacao-rq3/rq3-limitacoes.md)

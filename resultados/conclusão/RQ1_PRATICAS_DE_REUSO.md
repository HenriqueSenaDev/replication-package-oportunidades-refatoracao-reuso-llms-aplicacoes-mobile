# RQ1 — Quais práticas foram mais frequentes e consideradas corretas?

A análise segue o [guia de análise](../avaliacao-humana/GUIA_DE_ANALISE.md). A análise qualitativa abrange **157 refatorações em 12 combinações de modelo e projeto**, com classificações baseadas na inspeção do código.

**Extração e centralização** foi a prática mais frequente, presente em 141/157 (89,8%) refatorações. A segunda foi **abstração e parametrização**, em 97/157 (61,8%). A inspeção classificou como corretas 138/141 (97,9%) das refatorações que usaram a primeira prática e 94/97 (96,9%) das que usaram a segunda.

Cada categoria é contada uma vez por refatoração. Como uma linha pode ter várias categorias, as frequências podem somar mais de 100%. Todos os registros têm classificação válida e conclusiva de prática e de corretude. As opções de prática não identificada, outra e inconclusiva tiveram zero registros.

| Prática | Ocorrências / total | Corretas | Parciais | Incorretas | Inconclusivas | Corretas / conclusivas |
| --- | --- | --- | --- | --- | --- | --- |
| Extração e centralização | 141/157 (89,8%) | 138 | 2 | 1 | 0 | 138/141 (97,9%) |
| Abstração e parametrização | 97/157 (61,8%) | 94 | 2 | 1 | 0 | 94/97 (96,9%) |
| Componentização e modularização | 31/157 (19,7%) | 30 | 0 | 1 | 0 | 30/31 (96,8%) |
| Composição e delegação | 54/157 (34,4%) | 51 | 3 | 0 | 0 | 51/54 (94,4%) |
| Reúso de ativo existente | 31/157 (19,7%) | 29 | 2 | 0 | 0 | 29/31 (93,5%) |
| Padrão GoF | 33/157 (21,0%) | 31 | 1 | 1 | 0 | 31/33 (93,9%) |

### Distribuição por modelo e projeto

Cada célula indica **ocorrências / corretas**. A frequência da prática usa o total da linha como denominador. A proporção de corretas usa as ocorrências da própria prática.

| Modelo | Projeto | Total | Extração | Abstração | Componentização | Composição | Ativo existente | GoF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT | [AntennaPod](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/avaliacao_humana/antennapod-gpt.csv) | 8 | 8/8 | 7/7 | 1/1 | 3/3 | 0/0 | 0/0 |
| GPT | [SeriesGuide](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/avaliacao_humana/seriesguide-gpt.csv) | 6 | 6/6 | 5/5 | 0/0 | 4/4 | 0/0 | 0/0 |
| GPT | [Nextcloud Android](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/avaliacao_humana/nextcloud-gpt.csv) | 10 | 7/7 | 5/5 | 0/0 | 5/5 | 4/4 | 0/0 |
| GPT | [Signal Android](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/avaliacao_humana/signal-gpt.csv) | 8 | 8/8 | 4/4 | 1/1 | 6/6 | 3/3 | 0/0 |
| Claude | [AntennaPod](../pos-refatoracao/CLAUDE-OPUS-5.5/avaliacao_humana/antennapod-claude.csv) | 9 | 9/9 | 8/8 | 0/0 | 0/0 | 0/0 | 2/2 |
| Claude | [SeriesGuide](../pos-refatoracao/CLAUDE-OPUS-5.5/avaliacao_humana/seriesguide-claude.csv) | 11 | 11/11 | 10/10 | 0/0 | 0/0 | 1/1 | 3/3 |
| Claude | [Nextcloud Android](../pos-refatoracao/CLAUDE-OPUS-5.5/avaliacao_humana/nextcloud-claude.csv) | 11 | 11/10 | 3/2 | 1/1 | 9/9 | 3/3 | 2/1 |
| Claude | [Signal Android](../pos-refatoracao/CLAUDE-OPUS-5.5/avaliacao_humana/signal-claude.csv) | 9 | 6/6 | 3/3 | 0/0 | 7/6 | 4/3 | 0/0 |
| Gemini | [AntennaPod](../pos-refatoracao/Gemini-4-Neon-High/avaliacao_humana/antennapod-gemini.csv) | 20 | 19/19 | 16/16 | 4/4 | 1/1 | 4/4 | 11/11 |
| Gemini | [SeriesGuide](../pos-refatoracao/Gemini-4-Neon-High/avaliacao_humana/seriesguide-gemini.csv) | 19 | 19/19 | 15/15 | 4/4 | 1/1 | 2/2 | 5/5 |
| Gemini | [Nextcloud Android](../pos-refatoracao/Gemini-4-Neon-High/avaliacao_humana/nextcloud-gemini.csv) | 24 | 19/17 | 13/11 | 9/8 | 10/9 | 5/5 | 6/5 |
| Gemini | [Signal Android](../pos-refatoracao/Gemini-4-Neon-High/avaliacao_humana/signal-gemini.csv) | 22 | 18/18 | 8/8 | 11/11 | 8/7 | 5/4 | 4/4 |

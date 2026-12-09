# RQ2 — Quais falhas e limitações se repetiram?

A análise segue o [guia de análise](../avaliacao-humana/GUIA_DE_ANALISE.md). A análise qualitativa abrange **157 refatorações em 12 combinações de modelo e projeto**, com classificações baseadas na inspeção do código.

**Quebra de contrato** apareceu no Claude e no Gemini, em 4/157 (2,5%) registros. Um erro de compilação pôde ser atribuído a uma refatoração, 1/157 (0,6%). Em 152/157 (96,8%), a inspeção não identificou falha.

### Corretude e falhas por modelo e projeto

A precisão por inspeção divide as classificações corretas pelo total de avaliações conclusivas. As frequências de falhas usam todas as linhas com classificação válida, incluindo aquelas sem falha identificada.

| Modelo | Projeto | N | Corretas | Parciais | Incorretas | Precisão | Quebra de contrato | Erro de compilação | Sem falha identificada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT | AntennaPod | 8 | 8 | 0 | 0 | 8/8 (100,0%) | 0/8 (0,0%) | 0/8 (0,0%) | 8/8 (100,0%) |
| GPT | SeriesGuide | 6 | 6 | 0 | 0 | 6/6 (100,0%) | 0/6 (0,0%) | 0/6 (0,0%) | 6/6 (100,0%) |
| GPT | Nextcloud Android | 10 | 10 | 0 | 0 | 10/10 (100,0%) | 0/10 (0,0%) | 0/10 (0,0%) | 10/10 (100,0%) |
| GPT | Signal Android | 8 | 8 | 0 | 0 | 8/8 (100,0%) | 0/8 (0,0%) | 0/8 (0,0%) | 8/8 (100,0%) |
| Claude | AntennaPod | 9 | 9 | 0 | 0 | 9/9 (100,0%) | 0/9 (0,0%) | 0/9 (0,0%) | 9/9 (100,0%) |
| Claude | SeriesGuide | 11 | 11 | 0 | 0 | 11/11 (100,0%) | 0/11 (0,0%) | 0/11 (0,0%) | 11/11 (100,0%) |
| Claude | Nextcloud Android | 11 | 10 | 1 | 0 | 10/11 (90,9%) | 1/11 (9,1%) | 0/11 (0,0%) | 10/11 (90,9%) |
| Claude | Signal Android | 9 | 8 | 1 | 0 | 8/9 (88,9%) | 1/9 (11,1%) | 0/9 (0,0%) | 8/9 (88,9%) |
| Gemini | AntennaPod | 20 | 20 | 0 | 0 | 20/20 (100,0%) | 0/20 (0,0%) | 0/20 (0,0%) | 20/20 (100,0%) |
| Gemini | SeriesGuide | 19 | 19 | 0 | 0 | 19/19 (100,0%) | 0/19 (0,0%) | 0/19 (0,0%) | 19/19 (100,0%) |
| Gemini | Nextcloud Android | 24 | 22 | 1 | 1 | 22/24 (91,7%) | 1/24 (4,2%) | 1/24 (4,2%) | 22/24 (91,7%) |
| Gemini | Signal Android | 22 | 21 | 1 | 0 | 21/22 (95,5%) | 1/22 (4,5%) | 0/22 (0,0%) | 21/22 (95,5%) |
| GPT | **Total do modelo** | 32 | 32 | 0 | 0 | 32/32 (100,0%) | 0/32 (0,0%) | 0/32 (0,0%) | 32/32 (100,0%) |
| Claude | **Total do modelo** | 40 | 38 | 2 | 0 | 38/40 (95,0%) | 2/40 (5,0%) | 0/40 (0,0%) | 38/40 (95,0%) |
| Gemini | **Total do modelo** | 85 | 82 | 2 | 1 | 82/85 (96,5%) | 2/85 (2,4%) | 1/85 (1,2%) | 82/85 (96,5%) |

Não houve confirmações parciais, não confirmadas ou inconclusivas. Não houve campos de corretude ou falha ausentes ou inconclusivos, e as demais categorias de falha registraram zero ocorrências.

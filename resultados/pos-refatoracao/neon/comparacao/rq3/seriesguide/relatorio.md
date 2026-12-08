# RQ3 — Gemini 4 Neon High no SeriesGuide

## Revisões e proveniência

O commit pós `0af808a0cda052e8327d76525581ff07e07b66b7` tem o baseline `d80704ab561a411d17c9454330930281265b72b8` como único pai imediato. O diff das árvores contém 67 modificações e sete adições, todas em arquivos Kotlin `.kt` do módulo `app`. Não houve exclusões ou renomes de arquivo no diff.

Os resumos SonarQube correspondem aos commits e registram `SUCCESS` e a variante `pureDebug`. Os identificadores das análises são `c20e5d4e-8359-4fb1-8240-2d0fb98802ca` (pré) e `307725ff-5739-4f9b-a24a-aed78c7c83c4` (pós). O pareamento usa a complexidade do CSV de produção por caminho.

Os CSVs CodeQL normalizados contêm 1.646 registros no pré e 1.664 no pós. O protocolo pré e os metadados pós descrevem a compilação `pureDebug` com os mesmos módulos e tarefas, incluindo testes unitários e instrumentados de `app`. Os metadados pós registram CodeQL 2.27.6, a consulta de dependências diretas, a normalização por caminho e a preparação local com patch do scanner Gradle e placeholder do Google Services. A auditoria pós registra 673/674 arquivos no arquivo de fontes. O caminho ausente, `api/src/main/java/com/battlelancer/seriesguide/api/package-info.java`, está fora do diff. A cobertura de extração pré não foi inferida a partir da presença no CSV. [Protocolo pré](../../../../../../especificidades/seriesguide.md) · [Metadados pós](../../../metadados-seriesguide.md) · [Auditoria de extração pós](../../../metricas-estaticas/code-ql/seriesguide/seriesguide-neon-auditoria-cobertura.txt)

## Resultados locais

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Soma das magnitudes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complexidade ciclomática | 67 | 46 | 12 | 9 | −158 | 230 |
| Acoplamento total | 66 | 34 | 18 | 14 | −127 | 217 |
| Acoplamento a código-fonte | 66 | 31 | 23 | 12 | −91 | 145 |

Os deltas são pós menos pré. Os sete arquivos adicionados somam 69 pontos de complexidade no pós. Eles têm valor pré e delta vazios, e os 69 pontos ficam fora do delta pareado de −158. Os seis scripts Gradle `.kts` aparecem nos CSVs SonarQube sem complexidade nos dois lados e estão fora do diff. A auditoria lista os seis caminhos e preserva as células vazias. Uma manutenção exige duas medições e delta zero.

## Cobertura e correspondência

- SonarQube tem complexidade medida para 67/67 arquivos do pré e 74/74 do pós. Os mesmos caminhos têm registros no CSV CodeQL dos respectivos lados.
- Os caminhos do diff contêm 155 registros CodeQL no pré e 173 no pós. O pareamento por unicidade mútua encontrou 146 pares, dos quais 66 têm declaração alterada e 80 têm declaração preservada.
- Houve zero registros classificados com correspondência ambígua. Ficaram sem pareamento nove registros no pré e 27 no pós. Desses, três de cada lado ficaram sem âncora sintática e os demais são seis registros no pré sem par confiável no pós e 24 registros no pós sem par confiável no pré. O CSV de agrupamentos lista 16 chaves repetidas por versão, dez com algum registro sem par.
- A auditoria de declarações nomeadas encontrou `AutoBackupTask` sem vínculo sintático inequívoco dos dois lados. É uma limitação de correspondência no recorte, mesmo com presença de registros no caminho.

Os valores descrevem os pares elegíveis no diff. As adições, as ausências e os registros sem vínculo permanecem rastreáveis nas tabelas.

## Artefatos e reprodução

- [Resumo](resumo.csv), [arquivos](arquivos.csv), [tipos](tipos.csv) e [status](status.csv).
- [Cobertura por arquivo](auditoria/cobertura-codeql-por-arquivo.csv), [agrupamentos](auditoria/agrupamentos-codeql.csv), [declarações sem vínculo](auditoria/declaracoes-sem-vinculo-codeql.csv), [exclusões de scripts Gradle](auditoria/exclusoes-kts.csv) e [proveniência com SHA-256](auditoria/proveniencia.json).
- [Comandos de reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md).

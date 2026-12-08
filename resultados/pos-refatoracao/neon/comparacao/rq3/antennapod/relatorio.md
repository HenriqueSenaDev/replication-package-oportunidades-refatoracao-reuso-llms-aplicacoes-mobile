# RQ3 — Gemini 4 Neon High no AntennaPod

## Revisões e escopo

O baseline é `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc`. O pós-refatoração é `b5d318611039f1c6eef07241c51710e3ad08c334`, cujo único pai imediato é o baseline. A inspeção foi feita sobre os objetos de um clone bare do fork Gemini. O intervalo contém um commit. O diff entre as árvores, com detecção de renomes e diferenças exclusivas de finais de linha ignoradas, contém 86 modificações e 20 adições Java/Kotlin. No recorte, não houve remoções ou renomes de arquivo. Alterações em outros formatos ficaram fora da análise.

A complexidade ciclomática SonarQube foi comparada por caminho nos CSVs de produção da variante `playDebug`. Os JSONs de resumo registram `SUCCESS`, os dois commits esperados e as análises `382c16ce-215a-4f45-88a6-32fe082866a0` (pré) e `d119aad1-93f4-4694-a39a-c105ab71de52` (pós). O scanner registrou avisos sobre bibliotecas Java, tipos não resolvidos e recursos de prévia.

Os CSVs CodeQL usam a mesma consulta de dependências diretas por tipo de origem. O protocolo pré e os metadados pós documentam `playDebug` com as mesmas tarefas de produção e compilação de testes. O pós documenta CodeQL 2.27.6 e a normalização dos caminhos relativos ao clone. No pós, 661 de 666 arquivos Java/Kotlin rastreados estavam no arquivo de fontes da base. As cinco ausências pertencem ao flavor `free` e estão fora do diff analisado. A cobertura local do pré foi verificada por presença no CSV da consulta. [Protocolo pré](../../../../../../especificidades/antennapod.md) · [Metadados pós](../../../metadados-antennapod.md) · [Auditoria de extração pós](../../../metricas-estaticas/code-ql/antennapod/antennapod-neon-auditoria-cobertura.txt)

## Resultados locais

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Soma das magnitudes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complexidade ciclomática | 86 | 53 | 12 | 21 | −215 | 351 |
| Acoplamento total | 104 | 64 | 21 | 19 | −198 | 332 |
| Acoplamento a código-fonte | 104 | 31 | 37 | 36 | −27 | 151 |

O delta de cada par é pós menos pré. A soma das magnitudes usa o módulo de cada delta. As 20 adições têm 167 pontos de complexidade no pós. Elas ficam fora do delta pareado, pois não têm medição pré. Zero em um delta pareado representa manutenção. Células vazias indicam valor ausente ou delta inaplicável.

## Cobertura e pareamento

- SonarQube e CodeQL cobrem os caminhos de 86/86 arquivos no pré e 106/106 no pós. A cobertura CodeQL aqui significa presença de registros por caminho.
- CodeQL retornou 385 registros no pré e 410 no pós para os caminhos do diff. Foram pareados 285 tipos, dos quais 104 tiveram a declaração alterada e entraram na comparação. Os 181 pares com declaração preservada estão registrados para rastreabilidade. Dos pares, 237 foram vinculados por nome e âncora Git, 40 por nome único no arquivo e oito por declaração idêntica no arquivo. Nenhum par contabilizado dependeu de um vínculo de tipo movido ou renomeado.
- Ficaram fora dos cálculos 119 registros com correspondência ambígua, sete sem âncora sintática e 99 sem par confiável. São contagens de registros ao longo das duas revisões. O pareamento exige unicidade mútua. Uma declaração nova, removida ou sem vínculo confiável pode manter valores observados de um lado, com o delta em branco.
- A auditoria sintática não encontrou declarações nomeadas sem vínculo em nenhum dos lados. Essa verificação e a presença de registros por caminho têm escopo local e não medem a completude semântica da extração.

Os totais descrevem o efeito líquido nos pares elegíveis. Eles não incluem as métricas globais do aplicativo nem permitem atribuir uma variação a uma refatoração específica.

## Artefatos e reprodução

- [Resumo](resumo.csv), [arquivos](arquivos.csv), [tipos](tipos.csv) e [status](status.csv).
- [Cobertura por arquivo](auditoria/cobertura-codeql-por-arquivo.csv), [agrupamentos](auditoria/agrupamentos-codeql.csv), [declarações sem vínculo](auditoria/declaracoes-sem-vinculo-codeql.csv) e [proveniência com SHA-256](auditoria/proveniencia.json).
- [Configuração e comandos de reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md).

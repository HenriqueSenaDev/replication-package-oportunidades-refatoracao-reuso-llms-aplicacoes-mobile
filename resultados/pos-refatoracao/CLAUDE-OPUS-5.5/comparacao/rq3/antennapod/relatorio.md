# RQ3 — Claude Opus 5.5 no AntennaPod

O commit pós `58359170bfebf7dce0dc325f732c6a922491c07b` tem o baseline `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc` como único pai imediato. O diff Git contém 31 arquivos Java/Kotlin modificados, quatro adicionados e nenhum removido ou detectado como renomeado.

Os metadados SonarQube registram `playDebug`, código de produção e `SUCCESS` nos dois commits. Os IDs são `382c16ce-215a-4f45-88a6-32fe082866a0` (pré) e `2f639092-79b8-4c13-bcf7-59f573921e2a` (pós). A documentação do modelo registra a mesma variante, tarefas Gradle e consulta CodeQL do baseline, com compilação das fontes de produção e de testes selecionados. Ela registra também que a ausência na cobertura da captura pós se limitou ao flavor `free`, fora de `playDebug`. A auditoria original do arquivo de fontes e o log da captura ficam locais segundo essa documentação e não foram localizados no workspace. A cobertura local abaixo foi verificada diretamente nos CSVs. [Registro da coleta Claude](../../../README.md) · [Protocolo pré](../../../../../../especificidades/antennapod.md)

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Soma das magnitudes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complexidade ciclomática | 31 | 24 | 4 | 3 | −77 | 91 |
| Acoplamento total | 32 | 21 | 4 | 7 | −60 | 86 |
| Acoplamento a código-fonte | 32 | 12 | 6 | 14 | −10 | 40 |

Os quatro arquivos adicionados somam 33 pontos de complexidade no pós. O valor pré e o delta desses arquivos ficam vazios. Os dois CSVs de cada ferramenta cobrem os caminhos presentes no diff, 31/31 no pré e 35/35 no pós.

CodeQL retornou 74 registros no pré e 76 no pós para esses caminhos. Dos 71 pares inequívocos, 32 têm alteração e 39 têm declaração preservada. Três registros pré e cinco pós ficaram sem par confiável. A auditoria não encontrou registros classificados como ambíguos, sem âncora sintática ou declarações nomeadas sem vínculo.

Os deltas são pós menos pré nos pares elegíveis. A presença de registros por caminho confirma a cobertura observada no recorte. A completude semântica da extração e o efeito de refatorações individuais ficam fora do que os CSVs demonstram.

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditoria](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

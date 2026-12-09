# RQ3 — Claude Opus 5.5 no SeriesGuide

O commit pós `a93b9cd3020300b029ee7f8087dd570aaf6cea6f` tem o baseline `d80704ab561a411d17c9454330930281265b72b8` como único pai imediato. O diff Git contém 35 arquivos Java/Kotlin modificados, oito adicionados e dois removidos. O Git não detectou renomes no limiar adotado.

Os metadados SonarQube registram `pureDebug`, código de produção e `SUCCESS` nos dois commits. Os IDs são `c20e5d4e-8359-4fb1-8240-2d0fb98802ca` (pré) e `1b060223-05da-4b69-9f50-e1fbfcb58980` (pós). A documentação do modelo registra a mesma variante, tarefas Gradle e consulta CodeQL do baseline. O protocolo inclui `app`, `api`, `backend` e `widgets`, com compilação dos testes selecionados. A documentação registra a normalização do prefixo Windows `R:/` e indica `api/.../package-info.java` como a única ausência de cobertura pós. Esse caminho ficou fora do diff. A auditoria original do arquivo de fontes e o log da captura ficam locais segundo essa documentação e não foram localizados no workspace. [Registro da coleta Claude](../../../README.md) · [Protocolo pré](../../../../../../especificidades/seriesguide.md)

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Soma das magnitudes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Complexidade ciclomática | 35 | 27 | 6 | 2 | −72 | 86 |
| Acoplamento total | 35 | 16 | 7 | 12 | −41 | 77 |
| Acoplamento a código-fonte | 35 | 13 | 7 | 15 | −15 | 61 |

Os oito arquivos novos somam 38 pontos de complexidade no pós. Os dois removidos somavam dois pontos no pré. Adições e remoções ficam com delta vazio e fora dos deltas pareados. Os seis scripts Gradle `.kts` com complexidade ausente nos CSVs SonarQube estão fora do diff.

SonarQube e CodeQL cobrem todos os caminhos do recorte nas versões em que existem, 37/37 no pré e 43/43 no pós. CodeQL retornou 89 registros no pré e 107 no pós. Dos 87 pares inequívocos, 35 têm alteração e 52 têm declaração preservada. Dois registros pré e 20 pós ficaram sem par confiável. A auditoria não encontrou registros classificados como ambíguos, sem âncora sintática ou declarações nomeadas sem vínculo.

Os deltas são pós menos pré nos pares elegíveis. A presença de registros foi verificada nos CSVs e comprova a cobertura observada nesse recorte. Ela não resolve a completude semântica da extração nem permite atribuir os deltas a refatorações individuais.

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditoria](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

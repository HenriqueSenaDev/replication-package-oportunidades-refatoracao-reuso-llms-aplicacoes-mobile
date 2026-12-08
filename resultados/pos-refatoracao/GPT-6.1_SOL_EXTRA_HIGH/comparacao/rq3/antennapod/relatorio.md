# RQ3 — GPT-6.1 Sol Extra High no AntennaPod

## Revisões e proveniência

O pós `dc30b2467fec59762816e2a8260814b151e89453` tem como único pai imediato o baseline `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc`. A inspeção Git confirmou os dois objetos e um commit no intervalo. O diff, com detecção de renomes a 50% e sem diferenças exclusivas de CR no fim da linha, encontrou 17 arquivos Java/Kotlin modificados e três adicionados. Não houve remoções ou renomes detectados nesse recorte.

Os JSONs de resumo e execução SonarQube concordam sobre os commits, `playDebug` e `SUCCESS`. As análises são `382c16ce-215a-4f45-88a6-32fe082866a0` (pré) e `23bdc56b-7254-4fbc-9ee0-9ad08ee36609` (pós). A comparação utiliza complexidade de produção. [Protocolo do baseline](../../../../../../especificidades/antennapod.md)

**CodeQL provisório.** O baseline documenta a captura `playDebug` com produção e testes selecionados. No pós, a nota do JSON SonarQube também identifica a captura CodeQL como `playDebug`. Os CSVs contêm 1.998 registros pré e 2.001 pós, com caminho relativo, nome do tipo, linha e ambas as contagens de acoplamento. A nota fornece evidência indireta da variante. Não foram localizados metadados da base pós, logs da captura, registro da consulta ou auditoria do arquivo de fontes que vinculem o CSV ao commit e confirmem as tarefas, conjuntos de fontes e consulta efetivamente usados. A correspondência com os caminhos e declarações do diff sustenta o cálculo local. Os hashes identificam as entradas usadas e não certificam sua origem.

## Resultados

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Situação |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Complexidade ciclomática | 17 | 9 | 4 | 4 | −15 | Verificada |
| Acoplamento direto total | 20 | 6 | 10 | 4 | −22 | Provisória |
| Acoplamento direto a código-fonte | 20 | 3 | 10 | 7 | −6 | Provisória |

Os deltas são pós menos pré. Os três arquivos novos somam 14 pontos de complexidade no pós, fora do delta pareado. Seus valores pré e deltas ficam vazios. Zero é manutenção quando os dois valores são observados e iguais.

## Cobertura e correspondência

SonarQube e CodeQL cobrem 17/17 caminhos no pré e 20/20 no pós. Para CodeQL, cobertura significa presença no CSV. Dos 28 registros pré e 31 pós nesses caminhos, 28 pares tiveram vínculo inequívoco. Vinte pares tinham declaração alterada e oito tinham declaração preservada. Três registros pós ficaram sem par confiável no pré. Não houve classificação de correspondência ambígua, registros sem âncora sintática ou declarações nomeadas sem vínculo. A auditoria listou duas chaves repetidas por versão, ambas resolvidas.

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditoria](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

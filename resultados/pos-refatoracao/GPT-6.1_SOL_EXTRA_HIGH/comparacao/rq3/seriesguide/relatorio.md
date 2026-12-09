# RQ3 — GPT-6.1 Sol Extra High no SeriesGuide

## Revisões e proveniência

O pós `0a30992282897243bbc873e5e57a62c66e0ca3ca` tem como único pai imediato o baseline `d80704ab561a411d17c9454330930281265b72b8`. A inspeção Git confirmou os dois objetos e um commit no intervalo. O diff, com detecção de renomes a 50% e sem diferenças exclusivas de CR no fim da linha, encontrou 17 arquivos Java/Kotlin modificados e três adicionados. Não houve remoções ou renomes detectados nesse recorte.

Os JSONs de resumo e execução SonarQube concordam sobre os commits, `pureDebug` e `SUCCESS`. As análises são `c20e5d4e-8359-4fb1-8240-2d0fb98802ca` (pré) e `45499799-5a8f-4a2b-915e-6a505e04f35a` (pós). A comparação utiliza complexidade de produção. [Protocolo do baseline](../../../../../../especificidades/seriesguide.md)

**CodeQL provisório.** O protocolo pré documenta `pureDebug`, os módulos `app`, `api`, `backend` e `widgets` e os testes selecionados de `app`. Os CSVs contêm 1.646 registros pré e 1.650 pós, com caminho relativo, nome do tipo, linha e ambas as contagens de acoplamento. O nome do CSV pós indica `puredebug-com-testes`. A presença de registros de teste no CSV sustenta a inclusão de testes, mas não identifica as tarefas efetivamente executadas. Não foram localizados metadados da base pós, logs da captura, registro da consulta ou auditoria do arquivo de fontes que vinculem o CSV ao commit e confirmem a configuração efetiva. Os hashes identificam as entradas usadas e não certificam sua origem.

## Resultados

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Situação |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Complexidade ciclomática | 17 | 7 | 3 | 7 | −7 | Verificada |
| Acoplamento direto total | 17 | 6 | 5 | 6 | −6 | Provisória |
| Acoplamento direto a código-fonte | 17 | 5 | 6 | 6 | −1 | Provisória |

Os deltas são pós menos pré. Os três arquivos novos somam seis pontos de complexidade no pós, fora do delta pareado. Seus valores pré e deltas ficam vazios. Os seis scripts Gradle `.kts` têm complexidade ausente nos dois CSVs SonarQube e estão fora do diff. A auditoria suplementar lista os caminhos com as células de complexidade vazias. [Exclusões de scripts Gradle](auditoria/exclusoes-kts.csv)

## Cobertura e correspondência

SonarQube e CodeQL cobrem 17/17 caminhos no pré e 20/20 no pós. Para CodeQL, cobertura significa presença no CSV. Dos 52 registros pré e 56 pós nesses caminhos, 51 pares tiveram vínculo inequívoco. Dezessete pares tinham declaração alterada e 34 tinham declaração preservada. Um registro pré e cinco pós ficaram sem par confiável. Não houve classificação de correspondência ambígua, registros sem âncora sintática ou declarações nomeadas sem vínculo. A auditoria listou três chaves repetidas por versão, uma com registro sem par.

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditoria](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

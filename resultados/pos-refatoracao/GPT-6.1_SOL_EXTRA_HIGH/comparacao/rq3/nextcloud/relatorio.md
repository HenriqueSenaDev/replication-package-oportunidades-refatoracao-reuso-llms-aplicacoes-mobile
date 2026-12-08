# RQ3 — GPT-6.1 Sol Extra High no Nextcloud Android

## Revisões e escopo

O Git confirmou os objetos e a topologia. O commit pós `289da3da2c34a1f9dd1f0e974401ca11777c774f` tem o baseline `846e22f76c10b2b156c5f9f3145d8643b85dbc79` como único pai imediato. O diff entre as árvores, com detecção de renomes a 50% e diferenças exclusivas de CR no fim de linha ignoradas, contém 17 arquivos Java/Kotlin modificados, três adicionados e nenhum removido ou renomeado.

Os metadados de resumo e execução SonarQube registram `SUCCESS`, variante `genericRelease` e os commits correspondentes. As análises são `848db528-f176-4354-88de-50e2019b08f7` no pré e `32762f12-1afa-43f2-8f4b-e52b4f3fa02e` no pós. Ambos os escopos SonarQube usam os conjuntos de fontes de produção `main`, `generic` e `release`. Os testes estão fora dessa comparação.

O protocolo CodeQL pré documenta `genericDebug`, incluindo `:app:assembleGenericDebug`, `:app:testGenericDebugUnitTest` e `:app:assembleGenericDebugAndroidTest`. O CSV pós contém registros de produção e teste. Seu nome indica `genericDebug` com testes, sem confirmação independente da variante executada. Os CSVs contêm 2.737 registros e 1.425 caminhos distintos no pré, e 2.740 registros e 1.428 caminhos distintos no pós. **A proveniência da captura pós não foi confirmada.** Os deltas de acoplamento são provisórios. [Protocolo pré](../../../../../../especificidades/nextcloud.md) · [Auditoria de proveniência das capturas GPT](../proveniencia-codeql.md)

## Resultados locais

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Situação |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Complexidade ciclomática | 17 | 15 | 1 | 1 | −53 | Verificada |
| Acoplamento direto total | 17 | 2 | 3 | 12 | +11 | Provisório |
| Acoplamento direto a código-fonte | 17 | 0 | 5 | 12 | +12 | Provisório |

Os três arquivos adicionados são `BooleanExtensions.kt`, com dois pontos de complexidade, `FileDataStorageManagerExtensions.kt`, com um ponto, e `PriorityComparator.kt`, com seis pontos. Os nove pontos observados no pós ficam fora do delta pareado. Os valores pré e os deltas das adições estão vazios. Os deltas dos pares são pós menos pré.

## Cobertura e pareamento

- SonarQube tem complexidade medida para 17/17 caminhos no pré e 20/20 no pós. Os mesmos caminhos têm registros nos respectivos CSVs CodeQL. Essa verificação mede presença no CSV.
- Dos 37 registros pré e 40 pós no diff, 35 pares tiveram vínculo inequívoco, sendo 17 com declaração alterada e 18 com declaração preservada. Os dois agrupamentos de caminho e nome repetidos foram resolvidos. A auditoria não classificou nenhum registro como ambíguo, sem âncora sintática ou declaração nomeada sem vínculo.
- Dois registros pré ficaram sem par confiável no pós, e cinco registros pós ficaram sem par no pré. Quatro dos cinco estão em arquivos novos. A ausência de pareamento em um arquivo existente não comprova criação ou remoção do tipo.

As contagens e os deltas líquidos foram recalculados a partir dos detalhes, e os hashes SHA-256 das entradas foram conferidos. Os resultados descrevem apenas os pares elegíveis no diff.

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditorias](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

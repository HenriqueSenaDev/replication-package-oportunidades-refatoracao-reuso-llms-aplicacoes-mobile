# RQ3 — GPT-6.1 Sol Extra High no Signal Android

## Revisões e SonarQube

O Git confirmou que o commit pós `2db9c3324019c24da474f5fb9035e4206e8813ed` tem o baseline `2dd57038758b7630c028dcfd5eaf4e27acc0b11a` como único pai imediato. O intervalo contém um commit. O diff das árvores, com detecção de renomes a 50% e diferenças exclusivas de CR no fim de linha ignoradas, encontrou 27 arquivos Java/Kotlin modificados e quatro adicionados. Não houve remoções ou renomes detectados.

Os resumos e registros de execução SonarQube concordam sobre os commits, a variante `playProdRelease` e o estado `SUCCESS`. As análises são `87a914fc-7096-4cca-9154-4e25a2006cd3` (pré) e `7c824563-bb51-405a-9cff-0680fedf6297` (pós). Os metadados descrevem produção `main/release` e módulos auxiliares selecionados. Ambos mencionam `wire-handler/lib` no escopo do SonarQube, sem bytecode próprio. A análise local usa apenas as medições de produção dos caminhos do diff.

## Decisão de escopo CodeQL

A comparação usa **somente a exportação principal em ambos os lados**. O protocolo pré documenta `playProdDebug` e a compilação das fontes de testes unitários, instrumentados e de screenshot selecionadas. As duas exportações principais contêm produção e registros de teste. Os subconjuntos de linhas em `/src/test/` e `/src/androidTest/` têm, respectivamente, 1.601 e 186 registros idênticos entre pré e pós. Isso confirma o conteúdo observado dos CSVs. A variante efetivamente executada, as tarefas, a base e a consulta pós permanecem sem confirmação independente. O nome do CSV fornece apenas um indício da variante. [Protocolo pré](../../../../../../especificidades/signal.md)

A exportação principal inclui 21.830 registros em 6.794 caminhos no pré e 21.837 registros em 6.798 caminhos no pós. Nenhuma das duas tem registros de origem em `wire-handler/lib`. Foi conferido que o baseline integrado é a soma dos registros da exportação principal e do suplemento. Ao selecionar o pré principal, ficam fora três registros do suplemento em dois caminhos, correspondentes a 14 pontos de acoplamento total e três a código-fonte no agregado global pré. Não foi localizado suplemento GPT pós compatível, nem log, base ou auditoria do arquivo de fontes que vinculem o CSV principal pós à execução.

O diff GPT não toca `wire-handler/lib`. A exclusão do suplemento pré não elimina caminhos elegíveis do recorte local. A análise publicada do Claude integrou o suplemento no pré e no pós. Os caminhos de origem dos dois suplementos também ficaram fora do diff local do Claude. Essa verificação explica a ausência de efeito direto nas linhas de origem elegíveis. Ela não comprova equivalência entre as capturas nem torna comparáveis os agregados globais do Signal entre os modelos. [Análise local do Claude](../../../../CLAUDE-OPUS-5.5/metricas-estaticas/auditoria-rq3/README.md)

## Resultados locais

| Métrica | Pares | Redução | Manutenção | Aumento | Delta líquido | Situação |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Complexidade ciclomática | 27 | 22 | 4 | 1 | −64 | Verificada |
| Acoplamento direto total | 27 | 13 | 11 | 3 | −10 | Provisório |
| Acoplamento direto a código-fonte | 27 | 0 | 19 | 8 | +8 | Provisório |

Os quatro arquivos adicionados somam 17 pontos de complexidade no pós. Seus valores pré e deltas ficam vazios. Nenhum desses pontos entra no delta pareado de −64. Os deltas dos pares são pós menos pré.

## Cobertura e correspondência

- SonarQube tem complexidade medida e CodeQL tem registros para 27/27 caminhos no pré e 31/31 no pós. No CodeQL isso mede presença no CSV e não a completude da extração.
- Dos 58 registros pré e 65 pós, 56 pares tiveram vínculo inequívoco. Vinte e sete tinham declaração alterada e 29 tinham declaração preservada.
- Dois registros pré e nove pós ficaram sem par confiável. Os nove pós estão em arquivos novos. Nenhum registro foi classificado como ambíguo ou sem âncora sintática, e a auditoria não encontrou declarações nomeadas sem vínculo. Dos nove agrupamentos de caminho e nome repetidos, um contém registro sem par.

## Parecer sobre a proveniência CodeQL do GPT

| Aplicativo | Classificação pós | Evidência que falta para validar |
| --- | --- | --- |
| AntennaPod | Parcialmente confirmada | A nota SonarQube declara `playDebug`. Falta vincular o CSV ao checkout capturado, à base, às tarefas efetivas e à consulta. |
| SeriesGuide | Não confirmada | O CSV contém testes, mas falta comprovar `pureDebug` no CodeQL, os módulos e as tarefas capturados, a base, o commit e a consulta. |
| Nextcloud | Não confirmada | O CSV contém testes, mas falta comprovar `genericDebug` no CodeQL, as tarefas de produção e teste efetivamente usadas, a base, o commit e a consulta. |
| Signal | Não confirmada | Falta vincular a captura principal ao commit, à variante `playProdDebug`, às tarefas, à base e à consulta. Uma comparação de escopo integrado com o Claude também exige um suplemento pós compatível, com a mesma rastreabilidade. |

Para os quatro aplicativos, a cadeia de evidências deve registrar versão do CodeQL e do pacote de consultas, hash da consulta, logs de criação e execução, cobertura do arquivo de fontes e vínculo entre base, resultado decodificado e CSV normalizado. Se essa documentação não puder ser recuperada, a validação definitiva exigirá captura e exportação pós documentadas em nova etapa. [Auditoria anterior dos outros três aplicativos](../proveniencia-codeql.md)

[Resumo](resumo.csv) · [Arquivos](arquivos.csv) · [Tipos](tipos.csv) · [Status](status.csv) · [Auditorias](auditoria/) · [Proveniência](auditoria/proveniencia.json) · [Reprodução](../../../../../../metricas-estaticas/scripts/rq3/README.md)

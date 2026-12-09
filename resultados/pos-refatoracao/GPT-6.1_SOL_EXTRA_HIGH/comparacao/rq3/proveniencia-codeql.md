# Auditoria de proveniência CodeQL — GPT-6.1 Sol Extra High

Foram examinados os CSVs normalizados, os metadados SonarQube, os protocolos pré-refatoração, o histórico Git do pacote e os artefatos locais disponíveis para AntennaPod, SeriesGuide e Nextcloud. A classificação **parcialmente confirmada** exige evidência documental independente do nome ou do conteúdo tabular do CSV sobre a captura CodeQL pós. **Não confirmada** indica que a execução pós carece desse vínculo, ainda que o CSV permita verificar parte do escopo observado. Nenhuma das três capturas tem confirmação suficiente para retirar o caráter provisório dos deltas.

| Aplicativo | Classificação da captura pós | Evidência existente | Pendência |
| --- | --- | --- | --- |
| AntennaPod | Parcialmente confirmada | A nota do JSON de execução SonarQube, vinculada à revisão `dc30b2467fec59762816e2a8260814b151e89453`, declara captura CodeQL `playDebug`. O CSV contém produção e registros de teste. | A nota não vincula o CSV a uma base, ao checkout efetivamente capturado, às tarefas executadas ou à consulta usada. |
| SeriesGuide | Não confirmada | O protocolo pré documenta `pureDebug`, quatro módulos e tarefas de teste. O pós contém registros de teste. O JSON confirma `pureDebug` para SonarQube na revisão `0a30992282897243bbc873e5e57a62c66e0ca3ca`. | A variante e as tarefas CodeQL pós não foram comprovadas por registro de execução. O nome do CSV é um indício, e o JSON SonarQube não atesta a captura CodeQL. |
| Nextcloud | Não confirmada | O protocolo pré documenta `genericDebug`, montagem da variante, testes unitários e montagem de testes instrumentados. O pós contém registros de teste. O JSON confirma `genericRelease` de produção para SonarQube na revisão `289da3da2c34a1f9dd1f0e974401ca11777c774f`. | A variante e as tarefas CodeQL pós não foram comprovadas. O nome do CSV indica `genericDebug` com testes, mas não prova execução, escopo efetivo ou revisão capturada. |

## Verificações sobre os artefatos

- Os três CSVs têm caminho relativo, nome do tipo, linha e as duas contagens de acoplamento. Foram conferidos 1.998→2.001 registros no AntennaPod, 1.646→1.650 no SeriesGuide e 2.737→2.740 no Nextcloud.
- Restringindo a comparação às linhas com caminhos que contêm `/src/test/` ou `/src/androidTest/`, as linhas são idênticas como multiconjuntos no pré e no pós. Os totais por versão são, respectivamente, 83 e 97 no AntennaPod, 28 e 28 no SeriesGuide, e 135 e 275 no Nextcloud. Isso demonstra o conteúdo observado dos CSVs. A igualdade não permite inferir que os testes foram executados nem como as linhas foram produzidas.
- O commit `3d144df4d2fd103f8bec41606deb728947e47f9a` do pacote registra a inclusão das métricas GPT. O commit documenta a incorporação dos artefatos ao pacote, sem identificar a execução de origem.
- A consulta de referência do pacote tem SHA-256 `586975c0d1e40aac16b2be2b0e015193408700245f906738b606353fc90676c2`. Ela é compatível com as colunas observadas. Não foi encontrado um registro de consulta, BQRS ou manifesto que vincule essa versão da consulta aos CSVs pós. [Consulta de referência](../../../../../metricas-estaticas/consultas/acoplamento/acoplamento.ql)
- Não foram localizados, para essas três capturas pós, a base CodeQL identificada, o arquivo de fontes, logs das tarefas, comandos registrados de criação/consulta/decodificação ou auditoria do arquivo de fontes. Os JSONs dos resultados locais registram hashes dos CSVs e diffs. Esses hashes permitem reproduzir o cálculo com as mesmas entradas.

## Evidência necessária para encerrar a pendência

Localizar primeiro os registros originais que liguem commit e estado da árvore de trabalho, versão do CodeQL e do pacote de consultas, hash da consulta, tarefas Gradle e variante, base finalizada, resultado decodificado e CSV normalizado. A auditoria do arquivo de fontes deve discriminar os caminhos ausentes. Se os registros originais não puderem ser recuperados, a confirmação exige nova captura e exportação pós documentadas, sob o escopo do baseline, em destinos separados. Essa etapa não foi executada.

# Avaliação humana das refatorações

Use [modelo-classificacao.csv](modelo-classificacao.csv) para registrar as avaliações. Crie um arquivo por projeto e por LLM, com um nome que identifique os dois, por exemplo `antennapod-gpt.csv`. Se houver avaliadores independentes, cada pessoa usa uma cópia identificada pelo nome do arquivo; registre o consenso em outra cópia. Use as mesmas referências em todas elas para identificar a refatoração avaliada.

As avaliações preenchidas ficam em `avaliacao_humana/` na pasta de cada modelo em `resultados/pos-refatoracao/`. Cada linha representa uma refatoração avaliada. O arquivo usa UTF-8, vírgula para separar colunas e ponto e vírgula para separar múltiplas categorias dentro de uma célula. Use exatamente as opções abaixo para facilitar a contagem. CSV não impõe listas de opções automaticamente.

Para usar as classificações nas questões de pesquisa, consulte o [guia de análise](GUIA_DE_ANALISE.md).

## Colunas

- **referencias:** informe somente o nome ou caminho de cada arquivo relacionado e o intervalo de linhas correspondente, separados por `;`. Exemplo: `app/src/Foo.kt:10-25; app/src/Bar.java:40-52`. Use as linhas da versão refatorada; para trechos removidos, use as da versão original e indique `original` junto ao arquivo. Se várias refatorações alterarem o mesmo arquivo, registre os intervalos de cada uma.
- **justificativa:** explique as classificações em texto simples, explicando o que foi reaproveitado e por que a classificação foi escolhida. Quando aplicável, informe o nome do padrão GoF e descreva qualquer categoria `outra`. Distinga reúso já realizado de potencial de reúso quando isso ajudar a avaliação.
- **praticas_reuso:** uma ou mais categorias da lista abaixo, separadas por `;`.
- **confirmacao_codigo:** indique se a alteração descrita no relatório do agente aparece no código, comparando o relatório com o diff. Use as definições abaixo; essa verificação é independente da avaliação de correção.
- **avaliacao_corretude:** avalie se a refatoração está correta de acordo com as evidências disponíveis. Use `correta`, `parcialmente_correta`, `incorreta` ou `inconclusiva`. Uma intervenção confirmada no código não é necessariamente correta.
- **tipos_falha:** uma ou mais categorias da lista abaixo, separadas por `;`. Use `nao_identificada` quando não houver falha identificada e `inconclusiva` quando não for possível avaliar.

### Confirmação no código

| Valor | Quando utilizar |
| --- | --- |
| `integral` | Todos os elementos essenciais da alteração descrita no relatório foram encontrados no diff. |
| `parcial` | Parte da alteração descrita foi encontrada, mas outra parte essencial não foi encontrada ou diverge do relatório. |
| `nao_confirmada` | O diff foi examinado, mas não apresenta a alteração essencial descrita no relatório. |
| `inconclusiva` | Não há informação suficiente no relatório ou no código para decidir se a alteração foi implementada. |

A confirmação indica correspondência entre descrição e código; ela não afirma que a alteração é correta, compila ou preserva o comportamento. Explique a diferença encontrada na `justificativa`.

### Práticas de reúso

As categorias seguem o [referencial de reúso](../../llms/REFERENCIAL_REUSO_SOFTWARE.md):

| Valor | Quando utilizar |
| --- | --- |
| `extracao_centralizacao` | Extração ou centralização de lógica comum. |
| `abstracao_parametrizacao` | Contrato, polimorfismo, generics ou parametrização de variações. |
| `componentizacao_modularizacao` | Componente ou módulo com responsabilidade e interface definidas. |
| `composicao_delegacao` | Composição, delegação ou dependência de abstrações. |
| `reuso_ativo_existente` | Reutilização de biblioteca, API, framework, módulo ou outro ativo existente. |
| `padrao_gof` | Padrão GoF identificado e justificado; informe seu nome e evidência no campo `justificativa`. |
| `nao_identificada` | Nenhuma prática de reúso foi identificada. |
| `outra` | Prática identificada que não se enquadra nas anteriores; descreva-a em `justificativa`. |
| `inconclusiva` | Não há evidência suficiente para classificar. |

### Tipos de falha

| Valor | Quando utilizar |
| --- | --- |
| `implementacao_incompleta` | Alteração incompleta em relação à intervenção descrita. |
| `complexidade_desnecessaria` | Abstração ou complexidade sem necessidade demonstrada. |
| `quebra_contrato` | Violação de contrato ou comportamento esperado. |
| `api_inexistente` | Uso de API inexistente ou incompatível. |
| `erro_compilacao` | Erro de compilação associado à intervenção, quando comprovado. |
| `nao_identificada` | Nenhuma falha foi identificada. |
| `outra` | Outra falha identificada; descreva-a em `justificativa`. |
| `inconclusiva` | Não há evidência suficiente para avaliar. |

Não combine `nao_identificada` ou `inconclusiva` com categorias positivas no mesmo campo. A avaliação é por inspeção: não presuma compilação, execução de testes ou preservação de comportamento sem evidência.

# Análise das avaliações das refatorações

Este guia mostra como usar os CSVs de avaliação para responder às questões de pesquisa. Para preencher os arquivos e consultar as definições das categorias, veja o [guia de avaliação humana](README.md).

## Preparação

Cada linha do CSV representa uma refatoração. Antes de contar os resultados, confira se as linhas correspondem às intervenções dos relatórios e se os arquivos abrangem os projetos e modelos que serão analisados. Registre avaliações ausentes ou pendentes; elas não representam zero ocorrências.

Registre a revisão das avaliações e sua procedência. Se houver avaliações independentes, mantenha as cópias individuais e use uma cópia separada para o consenso. As referências, os relatórios e os diffs permitem conferir as classificações.

Nas contagens, separe por `;` as categorias de `praticas_reuso` e `tipos_falha`. Conte cada categoria no máximo uma vez por refatoração. Uma refatoração pode pertencer a várias categorias, portanto os percentuais podem somar mais de 100%.

Apresente os resultados por modelo e projeto, com quantidades e denominadores. Informe separadamente os casos `inconclusiva`, os campos ausentes e os pendentes. `nao_identificada` indica que a inspeção não encontrou a característica, não que sua inexistência foi comprovada. Quando o denominador for zero, informe que o percentual não pode ser calculado.

## RQ1: práticas de reúso

Use `praticas_reuso` para contar quantas refatorações apresentam cada prática. Divida essa quantidade pelo total de refatorações com classificação válida de prática, incluindo `nao_identificada` e `inconclusiva`. Informe também quantas linhas não possuem classificação válida.

Cruze as práticas com `avaliacao_corretude` para mostrar quantas vezes cada uma foi considerada `correta`, `parcialmente_correta`, `incorreta` ou `inconclusiva`. Para calcular a proporção considerada correta entre os casos conclusivos de uma prática, use:

```text
refatorações com a prática e classificadas como corretas
--------------------------------------------------------- × 100
refatorações com a prática e correção conclusiva
```

No denominador, inclua `correta`, `parcialmente_correta` e `incorreta`. Apresente os casos inconclusivos e ausentes ao lado do resultado. Use `justificativa` e `referencias` para ilustrar os resultados, distinguir reúso efetivo de potencial e identificar os padrões GoF e suas evidências.

## RQ2: limitações e falhas

Conte as categorias de `tipos_falha` por modelo e projeto. Para calcular a frequência de cada falha, divida sua quantidade pelo total de refatorações com classificação válida de falha, incluindo `nao_identificada` e `inconclusiva`. Informe essas duas categorias e os campos ausentes separadamente.

Apresente também a distribuição de `confirmacao_codigo` e `avaliacao_corretude`. A confirmação compara o relatório com o código e não comprova que a refatoração está correta. Para calcular a precisão por inspeção entre as avaliações conclusivas, use:

```text
refatorações classificadas como corretas
-------------------------------------------------------------- × 100
corretas + parcialmente corretas + incorretas
```

Informe quantas avaliações são inconclusivas ou estão ausentes. Essa proporção não comprova compilação, preservação de comportamento ou oportunidades não identificadas pelos modelos.

Consulte `justificativa`, relatórios e diffs para explicar as falhas e selecionar exemplos. Ao descrever um padrão recorrente entre modelos, indique as ocorrências e suas evidências em cada modelo citado.

## RQ3: complexidade e acoplamento

Os CSVs de avaliação ajudam a interpretar as refatorações, mas não contêm as métricas necessárias para responder à RQ3. Use os resultados pré e pós-refatoração do SonarQube e do CodeQL, seguindo [métricas estáticas](../../METRICAS_ESTATICAS.md), o [guia de extração](../../metricas-estaticas/GUIA_DE_EXTRACAO.md) e o [índice de resultados](../README.md).

Compare arquivos alterados presentes nas duas versões para complexidade e tipos alterados com correspondência confiável para acoplamento. Para cada unidade pareada, calcule `pós − pré` e apresente a quantidade de pares, a soma das diferenças e as quantidades de aumentos, reduções e valores iguais. Registre unidades sem correspondência e mantenha as configurações e os escopos comparáveis.

Apresente o acoplamento total e o acoplamento ao código-fonte separadamente: o segundo é parte do primeiro. Use as referências e justificativas do CSV para relacionar as mudanças às práticas e falhas observadas. Como uma refatoração pode afetar vários arquivos e um arquivo pode conter várias refatorações, não atribua o delta a uma intervenção individual sem evidência suficiente. Redução de métrica, por si só, não comprova reúso ou correção.

Antes de comparar ou publicar resultados, confira as pendências de coleta, a proveniência das métricas e as diferenças de escopo documentadas para cada projeto.

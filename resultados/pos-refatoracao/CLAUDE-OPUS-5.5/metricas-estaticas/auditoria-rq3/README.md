# RQ3 — complexidade e acoplamento nos arquivos e tipos alterados

A unidade de complexidade é o arquivo Java ou Kotlin do diff. A unidade de acoplamento é o tipo com evidência de alteração e um par inequívoco no CodeQL. Os totais abaixo se referem a essas unidades locais.

## Resultados

| Projeto | Métrica | Pares | Aumento | Redução | Manutenção | Soma dos deltas | Soma das magnitudes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nextcloud | Complexidade | 33 | 7 | 14 | 12 | −22 | 54 |
| Signal | Complexidade | 53 | 5 | 0 | 48 | +7 | 7 |
| Nextcloud | Acoplamento total | 39 | 8 | 8 | 23 | −8 | 24 |
| Signal | Acoplamento total | 62 | 14 | 8 | 40 | +4 | 26 |
| Nextcloud | Acoplamento a código-fonte | 39 | 19 | 3 | 17 | +16 | 26 |
| Signal | Acoplamento a código-fonte | 62 | 29 | 0 | 33 | +29 | 29 |

O Nextcloud alterou 33 arquivos existentes e adicionou cinco. Os novos arquivos têm 22 pontos de complexidade medidos no pós. O Signal alterou 53 existentes e adicionou um, com complexidade medida de 0 no pós. As adições têm valor pré ausente e ficam fora da soma dos deltas. Nenhum arquivo Java/Kotlin existente no diff ficou sem medição SonarQube em um dos lados.

## Correspondência e cobertura

- Os commits pós são filhos imediatos dos respectivos commits pré. O Git detectou modificações e adições, sem exclusões ou renomeações de arquivos no recorte. Os blobs dos commits determinaram o conteúdo, inclusive nas análises de declarações. Diferenças exclusivas de finais de linha CRLF foram ignoradas.
- Os registros SonarQube foram vinculados pelo caminho relativo em cada versão, observando os pares que o Git identificou. O delta do arquivo é o valor pós menos o pré. A soma de magnitudes usa o módulo do delta de cada par.
- Para o CodeQL, foram usados os CSVs normalizados de `genericDebug` no Nextcloud e de `playProdDebug` com o suplemento `wire-handler/lib` no Signal. O nome, a linha e a declaração sintática ligam o registro à fonte. Para classes anônimas, lambdas e referências de método, a âncora de linha ou a identidade da declaração precisa sustentar o pareamento.
- Os pares exigem unicidade mútua. As regras testam, em ordem, nome com âncora no diff de linhas, nome único no arquivo, declaração idêntica no arquivo, nome único com declaração idêntica entre arquivos e declaração idêntica após mascarar seu identificador. Nenhum par contabilizado exigiu correspondência de tipo movido ou renomeado. Código extraído para uma declaração nova continua sem par quando o diff não sustenta identidade de tipo.
- Uma declaração pareada entra no denominador do acoplamento quando seus tokens mudam ou quando o par comprova mudança de caminho ou nome. Comentários, espaços entre tokens e corpos de tipos aninhados não entram na impressão sintática do tipo pai. Em Kotlin, a fachada de arquivo é avaliada pelos membros de nível superior. Alterações de métrica em declarações preservadas podem refletir efeitos de contexto e ficam registradas nos valores originais, fora dos deltas locais de tipos alterados.
- O Nextcloud tem cinco registros apenas no pós e 56 pares com declaração preservada. O Signal tem dois registros apenas no pós, 231 pares com declaração preservada e 168 registros sem âncora sintática inequívoca, distribuídos em 84 por versão. Esses 168 registros não representam 168 tipos distintos. O CSV de agrupamentos mantém chaves repetidas de caminho e nome, com linhas e quantidade de registros sem par. Seis agrupamentos de cada versão do Signal têm registros sem par.
- Todos os arquivos modificados tiveram registros CodeQL nos dois lados. A auditoria sintática não encontrou declarações nomeadas de classe, interface, enum, record ou objeto sem vínculo com um registro nos arquivos do recorte. Isso descreve a cobertura observada e não substitui a auditoria de extração ou a resolução semântica do CodeQL.

## Commits

| Projeto | Pré | Pós |
| --- | --- | --- |
| Nextcloud | `846e22f76c10b2b156c5f9f3145d8643b85dbc79` | `d3432835b10a2a597989d7dc67b57611c3eb0ca7` |
| Signal | `2dd57038758b7630c028dcfd5eaf4e27acc0b11a` | `2404e3769584de985a6e17e17c6ad8529daf9e2d` |

## Arquivos para o artigo

- [Resumo de variações](../../comparacao/rq3/resumo.csv), [medidas por arquivo](../../comparacao/rq3/arquivos.csv) e [medidas por tipo](../../comparacao/rq3/tipos.csv).
- [Contagem por situação](status.csv), [cobertura CodeQL por arquivo](cobertura-codeql-por-arquivo.csv), [agrupamentos CodeQL](agrupamentos-codeql.csv) e [declarações nomeadas sem vínculo](declaracoes-sem-vinculo-codeql.csv).
- [Direção das variações](../../comparacao/rq3/direcao-variacoes.pdf). *Proporção de pares comparáveis com redução, sem alteração ou com aumento, por projeto e métrica. Os segmentos mostram as contagens das categorias presentes, e n indica o total de pares em cada linha.*
- [Variação líquida](../../comparacao/rq3/variacao-liquida.pdf). *Soma das diferenças pós menos pré nos pares comparáveis, por projeto e métrica. Valores negativos indicam redução líquida e valores positivos indicam aumento líquido.*

As figuras vetoriais foram exportadas com 3,33 pol. (84,6 mm) de largura para inserção em uma coluna de um artigo de duas colunas. [Guia de figuras da classe ACM](https://www.sigplan-pages.sigplan.hosting.acm.org/sites/default/files/acmart/current/acmart.pdf#page=19).

## Reprodução

O [exportador dos diffs](../../../../../metricas-estaticas/scripts/exportar_diffs_rq3.py) recebe o diretório dos clones no WSL e um destino JSON novo. O [analisador da RQ3](../../../../../metricas-estaticas/scripts/analisar_rq3_claude.py) recebe esse JSON e um diretório de saída novo. O analisador usa Matplotlib 3.11.2, Tree-sitter 0.27.0, tree-sitter-java 0.23.5 e tree-sitter-kotlin 1.1.0. Os scripts leem as coletas já armazenadas.

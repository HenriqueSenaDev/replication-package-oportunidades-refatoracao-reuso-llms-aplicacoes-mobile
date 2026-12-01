# Métricas estáticas

As métricas estáticas caracterizam o código dos projetos antes das refatorações e poderão apoiar a comparação com o código refatorado. As duas ferramentas são usadas para Java e Kotlin; os resultados devem ser interpretados com seus respectivos escopos.

| Métrica | Ferramenta utilizada | Versão da coleta |
| --- | --- | --- |
| Complexidade ciclomática | SonarQube Community Build | 26.11.0.134175 |
| Acoplamento direto por tipo | CodeQL CLI, com consulta própria | 2.27.6 |

## Complexidade ciclomática — SonarQube

A complexidade ciclomática descreve a quantidade de caminhos de execução independentes de um trecho de código, considerando sua estrutura de controle. O SonarQube calcula a métrica a partir dos pontos de decisão reconhecidos em cada linguagem. O objetivo é caracterizar a complexidade dos códigos originais e, quando houver versões refatoradas analisadas no mesmo escopo, comparar seus valores.

O SonarQube foi escolhido por ser uma plataforma consolidada da SonarSource, amplamente utilizada na comunidade, com suporte a Java e Kotlin e definição documentada da métrica. Na coleta realizada, as medidas de complexidade referem-se ao **código de produção**; os testes não receberam essas medidas. As regras de cálculo podem variar entre linguagens, por isso os resultados são apresentados por linguagem.

Referências: [SonarQube](https://github.com/SonarSource/sonarqube) e [definição das métricas](https://docs.sonarsource.com/sonarqube-server/2026.1/user-guide/code-metrics/metrics-definition).

## Acoplamento direto por tipo — CodeQL

A consulta CodeQL conta os tipos dos quais cada tipo de origem depende diretamente, usando a relação `depends` da biblioteca Java do CodeQL. O objetivo é caracterizar dependências entre tipos e apoiar a comparação do acoplamento antes e depois das refatorações, considerando as limitações do escopo analisado.

Para cada tipo de origem, a consulta apresenta duas contagens:

- **Acoplamento total:** destinos identificados pela consulta, incluindo tipos externos ao código-fonte analisado.
- **Acoplamento a código-fonte:** subconjunto dos destinos identificados como pertencentes ao código-fonte da base CodeQL.

O CodeQL foi escolhido por ser mantido pelo GitHub, ter ampla presença na comunidade e fornecer uma biblioteca de análise comum para Java e Kotlin, permitindo executar a mesma consulta nas duas linguagens. A consulta usa tipos extraídos do código compilado; os destinos de código-fonte são relativos à base criada. Sua contagem de dependências é uma medida de acoplamento eferente e não deve ser automaticamente tratada como equivalente a todas as definições de CBO.

Referências: [projeto CodeQL](https://github.com/github/codeql) e [documentação da biblioteca CodeQL para Java](https://codeql.github.com/codeql-standard-libraries/java/semmle/code/java/Dependency.qll/module.Dependency.html).

## Escopo e interpretação

- O SonarQube mede o código de produção. A extração CodeQL inclui os conjuntos de testes compilados nas tarefas selecionadas; no Nextcloud, o comando de captura também executou testes unitários.
- A consulta CodeQL exclui tipos gerados pelo compilador e tipos em caminhos `build/` ou `.gradle/`. Outras formas de código gerado podem exigir filtros adicionais.
- Variantes, módulos e cobertura dependem da configuração de cada projeto. Consequentemente, os escopos de SonarQube e CodeQL não são necessariamente idênticos.
- As somas de acoplamento agregam contagens por tipo de origem e não representam pares únicos de tipos. Valores totais entre projetos também dependem do tamanho e do escopo analisado.

Os comandos de extração estão em [metricas-estaticas/](metricas-estaticas/GUIA_DE_EXTRACAO.md). As adaptações, variantes e limitações de cada projeto estão em [especificidades/](especificidades/).

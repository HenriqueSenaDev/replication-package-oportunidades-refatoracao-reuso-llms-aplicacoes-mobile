# Signal Android — métricas globais pós-refatoração

Commit pós-refatoração: `2404e3769584de985a6e17e17c6ad8529daf9e2d`.

## SonarQube · playProdRelease

| Métrica | Antes | Depois |
| --- | ---: | ---: |
| Complexidade total | 89913 | 89920 |
| Complexidade Java | 32133 | 32137 |
| Complexidade Kotlin | 57780 | 57783 |
| Funções | 39117 | 39124 |
| Classes | 11828 | 11828 |
| Linhas de código (NCLOC) | 596660 | 596654 |
| Linhas físicas | 769808 | 769843 |
| Arquivos de produção | 5680 | 5681 |

O SonarQube 26.11.0.134175 processou a análise `32e57017-2402-4871-bcae-43c834610447` com estado `SUCCESS`. O aviso de codificação UTF-8 em `BidiUtil.kt` ocorreu nas duas coletas. Os [CSV e JSON originais da análise](../../metricas-estaticas/sonar-qube/signal/) incluem os metadados de execução.

## CodeQL · playProdDebug com wire-handler/lib

| Métrica | Antes | Depois |
| --- | ---: | ---: |
| CodeQL · Total · tipos_origem | 21833 | 21835 |
| CodeQL · Total · acoplamento_total | 186190 | 186269 |
| CodeQL · Total · acoplamento_codigo_fonte | 89981 | 90011 |

[Resumo consolidado SonarQube e CodeQL](resumo.csv). Os percentuais são diferenças brutas entre as coletas.

A comparação integra a captura principal `playProdDebug` e o suplemento `wire-handler/lib` nas duas versões. O suplemento tem três registros, 14 acoplamentos totais e três a código-fonte em cada versão. A consulta de acoplamento original foi executada com CodeQL 2.27.6.

O build principal terminou com `BUILD SUCCESSFUL` e compilou as fontes de testes unitários, de instrumentação e de screenshot previstas no protocolo. As duas bases foram finalizadas e seus arquivos de fontes passaram no teste de integridade.

[Comparação por tipo](tipos.csv). A chave é o par caminho relativo e nome do tipo. A linha é preservada em cada registro. Chaves com mais de um registro em qualquer versão são agrupadas como ambíguas.

- agrupamento ambíguo: 600
- correspondência: 18190
- somente depois: 2

Caminhos com registros na consulta CodeQL antes/depois: 6796/6797. Comuns: 6796. Exclusivos do pré: 0. Exclusivos do pós: 1.

Auditoria de arquivos rastreados no arquivo de fontes do CodeQL:

- 6798/6868 arquivos presentes. [Auditoria signal-pos-claude-opus-5.5-playproddebug-auditoria-cobertura](../../metricas-estaticas/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug-auditoria-cobertura.txt)
- 2/6868 arquivos presentes. [Auditoria signal-pos-claude-opus-5.5-playproddebug-wire-handler-auditoria-cobertura](../../metricas-estaticas/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug-wire-handler-auditoria-cobertura.txt)

A presença no arquivo de fontes mede cobertura de arquivos. A precisão semântica depende da extração.

A união cobre **6.800 de 6.868 arquivos Java/Kotlin rastreados (99,01%)**. Os dois arquivos do suplemento estão ausentes do arquivo de fontes principal. Permanecem 68 ausências, com os caminhos detalhados na auditoria principal.

## Verificação do suplemento

O build isolado inicialmente rejeitou cinco artefatos sem checksums registrados. Os bytes no cache Gradle foram conferidos com a distribuição do Maven Central e seus SHA-256 foram registrados em uma cópia descartável do build. A verificação estrita permaneceu ativa. O checkout original do Signal foi preservado. [Registro de verificação dos artefatos](../../metricas-estaticas/code-ql/signal/wire-handler-artefatos-verificados.csv).

Os resultados normalizados estão no [CSV principal](../../metricas-estaticas/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug-acoplamento-relativo.csv), no [CSV do suplemento](../../metricas-estaticas/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug-wire-handler-acoplamento-relativo.csv) e no [CSV integrado](../../metricas-estaticas/code-ql/signal/signal-pos-claude-opus-5.5-playproddebug-acoplamento-relativo-com-wire-handler.csv).

# Nextcloud Android — métricas pós-refatoração

Commit pós-refatoração: `d3432835b10a2a597989d7dc67b57611c3eb0ca7`.

| Métrica | Antes | Depois |
| --- | ---: | ---: |
| SonarQube · Total · complexity | 16930 | 16930 |
| SonarQube · Total · functions | 8120 | 8151 |
| SonarQube · Total · classes | 1640 | 1642 |
| SonarQube · Total · ncloc | 110843 | 110725 |
| SonarQube · Total · lines | 148570 | 148522 |
| SonarQube · Total · files | 1184 | 1189 |
| CodeQL · Total · tipos_origem | 2737 | 2742 |
| CodeQL · Total · acoplamento_total | 26883 | 26901 |
| CodeQL · Total · acoplamento_codigo_fonte | 10088 | 10116 |
| SonarQube · Java · complexity | 4334 | 4339 |
| SonarQube · Kotlin · complexity | 12596 | 12591 |

[Resumo CSV](resumo.csv). Os percentuais no CSV são diferenças brutas entre as coletas.

SonarQube 26.11.0.134175 · `genericRelease` · análise `e8012e44-527d-4579-a906-410aa0138484` com estado `SUCCESS`.

[Comparação por tipo](tipos.csv). A chave é o par caminho relativo e nome do tipo. A linha é preservada em cada registro. Chaves com mais de um registro em qualquer versão são agrupadas como ambíguas.

- agrupamento ambíguo: 68
- correspondência: 2485
- somente depois: 5

Caminhos com registros na consulta CodeQL antes/depois: 1425/1430. Comuns: 1425. Exclusivos do pré: 0. Exclusivos do pós: 5.

Auditoria de arquivos rastreados no arquivo de fontes do CodeQL:

- 1430/1458 arquivos presentes. [Auditoria nextcloud-pos-claude-opus-5.5-genericdebug-auditoria-cobertura](../../metricas-estaticas/code-ql/nextcloud/nextcloud-pos-claude-opus-5.5-genericdebug-auditoria-cobertura.txt)

A presença no arquivo de fontes mede cobertura de arquivos. A precisão semântica depende da extração.

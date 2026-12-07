# Reprodução das métricas do Claude Opus 5.5

Os [resultados publicados no pacote](../../../resultados/pos-refatoracao/CLAUDE-OPUS-5.5/README.md) usam os mesmos extratores, consulta de acoplamento, normalizador e auditor de cobertura da coleta pré-refatoração. As ferramentas e os requisitos estão documentados em [FERRAMENTAS.md](../../../FERRAMENTAS.md) e no [guia de extração](../../GUIA_DE_EXTRACAO.md).

| Aplicativo | Commit pré | Commit pós | SonarQube | CodeQL |
| --- | --- | --- | --- | --- |
| Nextcloud | `846e22f76c10b2b156c5f9f3145d8643b85dbc79` | `d3432835b10a2a597989d7dc67b57611c3eb0ca7` | `genericRelease` | `genericDebug`, incluindo as tarefas de teste documentadas |
| Signal | `2dd57038758b7630c028dcfd5eaf4e27acc0b11a` | `2404e3769584de985a6e17e17c6ad8529daf9e2d` | `playProdRelease` | `playProdDebug` com as tarefas de compilação de testes e o suplemento `wire-handler/lib` |

## Extrações

Execute no WSL com JDK 21, Android SDK em `~/Android/Sdk`, CodeQL 2.27.6, SonarQube 26.11.0.134175 e SonarScanner CLI 7.2.0.5079. Os scripts esperam o workspace Linux em `~/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile` ou no caminho absoluto definido em `CLAUDE_WORKSPACE`. Nesse workspace, use os clones limpos dos commits pós em `repositorios/nextcloud-claude-opus-5.5` e `repositorios/Signal-Android-claude-opus-5.5`. As ferramentas instaladas e as bases ficam em `ferramentas/` no workspace Linux.

Para uma nova coleta, defina `CLAUDE_METRICAS` com o caminho absoluto de um diretório separado. Os nomes das variantes, parâmetros JVM, tarefas Gradle, versões e chamadas de extração estão nos scripts.

| Etapa | Script |
| --- | --- |
| Compilar produção | [Nextcloud](claude-nextcloud-build.sh) e [Signal](claude-signal.sh) com argumento `build` |
| Executar scanner e exportar CSV e JSON | [claude-sonar.sh](claude-sonar.sh) com argumento `nextcloud` ou `signal` |
| Capturar, consultar, decodificar, normalizar e auditar | [Nextcloud](claude-nextcloud-codeql.sh) e [Signal](claude-signal.sh) com argumento `codeql` |
| Recuperar somente o suplemento do Signal, quando o Gradle rejeitar os cinco artefatos registrados | [claude-signal-wire-retry.sh](claude-signal-wire-retry.sh), com `CLAUDE_SIGNAL_MAIN_DB` apontando para a base principal já finalizada |

Na coleta original, a configuração do scanner Signal que concluiu usou `CLAUDE_SCANNER_JAVA_OPTS=-Xmx3584m`. As [configurações Sonar](../../configuracoes/sonar/) fixam os conjuntos de fontes. O relatório Sonar registra avisos de análise. Na coleta CodeQL, a auditoria mede arquivos presentes no arquivo de fontes. A referência Signal soma o suplemento à base principal após conferir que os caminhos não se sobrepõem. Os logs antigos e os detalhes da recuperação estão no [registro de execução](../../../resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas/EXECUCAO.md). Os orquestradores de retomada ficam em [histórico](historico/).

## Comparações e figuras

Gere uma comparação global nova a partir dos CSVs e JSONs existentes:

```bash
python3 metricas-estaticas/scripts/claude/claude-comparar.py --saida ferramentas/comparacao-reproduzida
```

Use `--projeto nextcloud` ou `--projeto signal` para limitar a seleção, e `--metricas` para apontar para outra coleta. A saída contém o resumo por linguagem e os pares CodeQL agrupados por caminho e nome. A RQ3 usa um recorte local e um pareamento independente.

```bash
python3 metricas-estaticas/scripts/exportar_diffs_rq3.py repositorios ferramentas/rq3-diffs-reproduzidos.json
python3 metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-diffs-reproduzidos.json ferramentas/rq3-reproduzida
```

Por padrão, os CSVs de auditoria são gravados na subpasta `auditoria/` da saída. Use `--auditoria` para indicar outro diretório de destino.

Use um ambiente Python com Matplotlib 3.11.2, tree-sitter 0.27.0, tree-sitter-java 0.23.5 e tree-sitter-kotlin 1.1.0. A [documentação da RQ3](../../../resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas/auditoria-rq3/README.md) explica os critérios de correspondência e exclusão, os CSVs e as legendas dos PDFs vetoriais.

Para atualizar apenas os PDFs a partir dos CSVs e relatórios existentes, execute os comandos abaixo na raiz do repositório. O primeiro usa Matplotlib e o segundo usa Markdown 3.8.2 e PyMuPDF 2.2.

```bash
python3 metricas-estaticas/scripts/figuras_rq3_claude.py resultados/pos-refatoracao/CLAUDE-OPUS-5.5/comparacao/rq3/resumo.csv
python3 metricas-estaticas/scripts/gerar_relatorios_claude.py
```

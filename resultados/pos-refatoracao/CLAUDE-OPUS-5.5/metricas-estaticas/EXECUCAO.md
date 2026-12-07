# Coleta pós-refatoração de Nextcloud e Signal

Início em 6 de dezembro de 2026. As coletas do Nextcloud e do Signal estão concluídas.

## Referências conferidas

| Projeto | Commit pós-refatoração | Complexidade total | Registros CodeQL | Acoplamento total | Acoplamento a código-fonte |
| --- | --- | ---: | ---: | ---: | ---: |
| Nextcloud | `d3432835b10a2a597989d7dc67b57611c3eb0ca7` | 16930 | 2737 | 26883 | 10088 |
| Signal | `2404e3769584de985a6e17e17c6ad8529daf9e2d` | 89913 | 21833 | 186190 | 89981 |

As colunas numéricas são pré-refatoração. A complexidade veio dos resumos SonarQube e o acoplamento foi somado a partir dos CSVs normalizados em [pré-refatoração](../../../pre-refatoracao/metricas-estaticas/). No Signal, a captura principal tem 21830 registros e a captura de `wire-handler/lib` acrescenta 3 registros, 14 acoplamentos totais e 3 a código-fonte.

## Execução

- [x] Conferir as origens dos commits no [README do modelo](../README.md). O fork do Signal é `https://github.com/Layssaoliveira26/Signal-Android.git`.
- [x] Validar o Ubuntu 24.04 no WSL 2 fora do isolamento da sessão. Dentro do isolamento, `wsl --list --verbose` retornou `Wsl/E_ACCESSDENIED`. No Ubuntu, `java -version` confirmou OpenJDK 21.0.13.1.
- [x] Verificar o serviço de análise. O Docker não estava acessível no Ubuntu e a porta 9000 não tinha SonarQube ativo. CodeQL e SonarScanner estavam ausentes do PATH do Ubuntu.
- [x] Confirmar as referências remotas e os commits dos dois clones limpos no sistema de arquivos do WSL, sob `~/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile/repositorios/`. O checkout inicial de Nextcloud no Windows excedeu o comprimento de caminho em arquivos de capturas de tela. A compilação usa o clone Linux.
- [x] Localizar e validar o CLI CodeQL 2.27.6 e o SonarScanner CLI 7.2.0.5079. O SDK Linux contém a plataforma 37.0, build tools 36.0.0, NDK 28.0.13004108 e CMake 3.22.1. O wrapper do Nextcloud confirmou Gradle 9.9.1 e o do Signal declara Gradle 9.6.0.
- [x] Validar a instância local SonarQube 26.11.0.134175 com estado `UP`. Foi escolhida a distribuição nativa Linux, restrita a loopback, porque o Docker Desktop estava parado e o link do CLI integrado apontava para uma montagem ausente.
- [x] Nextcloud. Compilar Kotlin e Java de `genericRelease` para SonarQube. Gradle concluiu em 32m53s.
- [x] Nextcloud. Build da captura CodeQL `genericDebug`, incluindo APK de instrumentação e testes unitários. Gradle concluiu em 47m32s. O log registrou 682 testes com `PASSED`.
- [x] Nextcloud. Finalizar a base CodeQL, executar a consulta, normalizar e auditar. Foram 2.742 registros, 26.901 acoplamentos totais e 10.116 a código-fonte.
- [x] Nextcloud. SonarQube `genericRelease` processado com sucesso e exportado em CSV e JSON. Complexidade de 16.930 em 1.189 arquivos de produção. O [relatório](../comparacao/nextcloud/relatorio.md) reúne os resultados.
- [x] Signal. Compilar `playProdRelease`, processar a análise SonarQube e exportar CSV e JSON.
- [x] Signal. Capturar `playProdDebug` com os conjuntos de testes e o suplemento `wire-handler/lib`. Executar a consulta CodeQL, normalizar os caminhos, auditar a cobertura e gerar o [relatório final](../comparacao/signal/relatorio.md).

Os [scripts de execução](../../../../metricas-estaticas/scripts/claude/README.md) ficam em `metricas-estaticas/scripts/claude/`, com os logs de compilação Sonar em `ferramentas/logs-claude/`. Os builds usam até dois workers. A captura CodeQL usa a consulta original de acoplamento.

O primeiro prazo de espera do SonarQube expirou durante a inicialização. As 150 migrações do banco terminaram e `/api/system/status` chegou a `UP` com a versão esperada. A instância foi pausada para liberar memória durante o build de produção. O build do Nextcloud preservou as tarefas e o heap de 2 GiB da coleta Sonar original. Para a nova captura CodeQL, o heap Gradle foi ajustado para 3 GiB devido à pressão de memória observada no KSP.

A primeira execução Sonar do Nextcloud parou com HTTP 400 durante a configuração da credencial, antes do scanner. A segunda parou por opções incompatíveis no curl. A credencial e o comando foram corrigidos, e a terceira execução exportou a tarefa SonarQube `8a5128f2-81eb-4ea7-9ae3-2d47127400a5` após `SUCCESS`.

O arquivo de fontes CodeQL pós-refatoração do Nextcloud contém 1.430 dos 1.458 arquivos Java/Kotlin rastreados. A consulta preservou todos os 1.425 caminhos com registros no baseline e adicionou cinco. Das chaves de comparação por caminho e tipo, 2.485 foram correspondências únicas, 68 são agrupamentos ambíguos e cinco aparecem somente na versão pós-refatoração.

## Retomada

- Nextcloud. Confirmados o estado `SUCCESS` do SonarQube, a finalização da base CodeQL, os CSVs e o relatório de comparação existentes.
- Signal. A execução anterior parou em `:Signal-Android:compilePlayProdReleaseKotlin`. A verificação no WSL encontrou o commit esperado, o checkout limpo e nenhuma compilação anterior ativa. A retomada usa o cache Gradle, heap de 4 GiB e o coletor de lixo padrão do JDK. O log anterior foi preservado.
- Signal. As tarefas Kotlin e Java do aplicativo `playProdRelease` concluíram com `BUILD SUCCESSFUL` em 17m53s. O Gradle reaproveitou 327 tarefas. Os módulos auxiliares compilaram em 8m50s e o classpath foi exportado em 1m10s.
- Signal. O primeiro scanner com heap de 2 GiB atingiu 100% na geração antiga do heap e acumulou mais de cinco minutos de pausas de coleta completa de lixo. A tentativa foi encerrada sem exportação. A fila repete o scanner com heap de 3,5 GiB, preservando o escopo, os binários e o classpath. O aviso UTF-8 em `BidiUtil.kt` também consta no baseline.
- Signal. A tentativa com 3,5 GiB terminou com `SUCCESS` no SonarQube, tarefa `780b8dee-6a4a-42ce-bc59-1dba6c7d902c`, análise `32e57017-2402-4871-bcae-43c834610447`. A complexidade foi 89.920 em 5.681 arquivos de produção. A captura CodeQL principal foi iniciada.
- O log da retomada está em `ferramentas/logs-claude/signal-retomada.log`. A comparação intermediária já registrava a cobertura de 6.798/6.868 arquivos da base principal.
- Signal. A captura principal foi iniciada no WSL pelo [script histórico de retomada](../../../../metricas-estaticas/scripts/claude/historico/claude-retomar-signal.sh), na base de trabalho `ferramentas/claude-signal-codeql/run.LZRcm5nk/main` do projeto Linux. O Gradle chegou às tarefas de compilação e preparação de testes enquanto o extrator gravava dados de análise. A finalização e o suplemento estão registrados abaixo.
- Signal. Antes da retomada, a última tarefa observada foi `:feature:media-send:compileDebugUnitTestKotlin`. Duas consultas posteriores ao WSL expiraram com `Wsl/Service/WSAETIMEDOUT`, sob pressão de memória no Windows. A sessão de captura permaneceu aberta e a base em andamento foi preservada. A comparação SonarQube já estava validada e consta no [relatório final](../comparacao/signal/relatorio.md). A seção seguinte registra a conclusão da captura e da auditoria.

## Conclusão do CodeQL do Signal

- A captura principal original permaneceu ativa após os timeouts. Gradle concluiu em 6h12m49s e o CodeQL finalizou `ferramentas/claude-signal-codeql/run.LZRcm5nk/main` no WSL. A consulta processou 21.832 registros, com 186.255 acoplamentos totais e 90.008 a código-fonte.
- A primeira captura de `wire-handler/lib` parou por falta de cinco hashes no Gradle. Uma cópia isolada com os SHA-256 verificados permitiu repetir somente o suplemento, com verificação estrita ativa. A base finalizada ficou em `ferramentas/claude-signal-codeql/wire-retry.AUDcOl9W/db` no WSL. Os dois arquivos de fontes passaram no teste de integridade.
- O suplemento acrescentou três registros, 14 acoplamentos totais e três a código-fonte. A comparação integrada passou de 186.190 para 186.269 acoplamentos totais e de 89.981 para 90.011 a código-fonte. A cobertura combinada foi de 6.800/6.868 arquivos rastreados.

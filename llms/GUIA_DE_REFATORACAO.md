# Guia de refatoração com agentes

Cada execução deve usar um agente e um repositório por vez. Para cada
combinação de agente e projeto, crie uma worktree e uma branch próprias,
a partir do commit original do projeto definido no estudo. Assim, todas
as execuções de um mesmo projeto partem da mesma versão do código.

As worktrees são diretórios de trabalho independentes associados ao
mesmo repositório Git. Elas permitem que agentes trabalhem em paralelo,
sem compartilhar alterações nas respectivas cópias do código. Configure
o ambiente de cada agente para limitar seu acesso à worktree atribuída e
ao arquivo de referência; worktrees, por si só, não impedem a leitura de
diretórios vizinhos.

## Preparação e execução

1. Crie uma worktree com uma branch exclusiva para a combinação de agente
   e projeto, a partir do commit original registrado para o projeto.
2. Disponibilize ao agente o conteúdo de
   [REFERENCIAL_REUSO_SOFTWARE.md](REFERENCIAL_REUSO_SOFTWARE.md) e
   forneça o [prompt de refatoração](PROMPT_REFATORACAO.md). Garanta que
   o arquivo de referência possa ser lido pelo agente, sem incorporá-lo
   às alterações do projeto.
3. Inicie o agente na worktree atribuída. Configure-o para executar o
   trabalho de forma autônoma: não deve fazer perguntas nem interromper a
   execução para aguardar respostas; deve prosseguir até concluir a
   análise, as alterações e o relatório solicitados.
4. Preserve as alterações e o relatório de cada execução separadamente,
   identificando o projeto, o agente e a versão do modelo. Caso a
   execução seja interrompida por uma limitação técnica, registre o
   estado obtido e o motivo da interrupção.

Os agentes devem respeitar as restrições do prompt: não compilar, não
executar testes e não executar ferramentas de análise ou extração de
métricas.

## Forks e pull requests

As alterações de uma worktree podem ser registradas em commits na sua
branch e enviadas a um fork do repositório correspondente. A branch do
fork pode, então, ser usada para abrir um pull request, permitindo revisar
as mudanças em relação ao código original. Criar o fork e o pull request
é uma etapa posterior à execução do agente.

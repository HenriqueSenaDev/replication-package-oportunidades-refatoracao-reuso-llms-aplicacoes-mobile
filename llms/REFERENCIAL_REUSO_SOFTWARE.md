# Referencial operacional de reúso de software

Este referencial operacional foi elaborado para ser **referenciado como contexto pelos code-agents da pesquisa**. Ele define conceitos, critérios e categorias para identificar, implementar e classificar refatorações voltadas ao reúso em codebases Java/Kotlin.

## 1. Definição operacional

Reúso de software é o aproveitamento de ativos existentes para construir ou evoluir software. Os ativos podem incluir código, componentes, bibliotecas, APIs, frameworks, padrões, testes e outros artefatos. Nesta pesquisa, o foco da análise automática são as mudanças no código-fonte que tornem uma solução existente utilizável em mais de um contexto, evitem reimplementar lógica comum ou criem um ativo de código com possibilidade concreta de reutilização.

Copiar e colar é uma forma ad hoc e pouco controlada de reúso. A extração de código só deve ser classificada como prática efetiva quando a mudança centralizar comportamento comum para uso compartilhado ou criar uma abstração/componente com contexto de uso concreto. Uma abstração extraída para um único uso, sem generalização ou possibilidade demonstrada de substituição, deve ser marcada como **potencial de reúso**, e não como reúso já realizado.

Os níveis de reúso considerados são: ad hoc; sistemático, por bibliotecas, frameworks e APIs; organizacional, por ativos mantidos e governados; e em larga escala, por plataformas, arquiteturas de referência e linhas de produtos. Os ativos podem incluir código, funções, classes, componentes, módulos, APIs, frameworks, serviços, testes, modelos e arquitetura. Os agentes devem priorizar oportunidades no código-fonte e registrar quando uma proposta depender de mudança arquitetural ou organizacional mais ampla.

## 2. Práticas que podem ser identificadas

Uma mudança pode receber mais de uma classificação quando houver evidência no diff e no código do repositório.

### 2.1 Extração e centralização de lógica comum

- Identificar comportamento duplicado ou implementações locais da mesma regra.
- Extrair a lógica comum para uma função ou método reutilizável, mantendo as variações como parâmetros quando isso representar o domínio real do problema.
- Reutilizar o elemento extraído em mais de um ponto de chamada ou módulo, em vez de manter cópias independentes.
- Preferir funções coesas e, quando apropriado, puras, sem efeitos colaterais ocultos.

Uma refatoração típica identifica uma operação comum em cálculos diferentes, extrai uma função utilitária e a reutiliza por meio de funções de domínio. A centralização reduz duplicação e pode favorecer coesão, testabilidade e reutilização em outros contextos.

### 2.2 Abstração e parametrização

- Criar ou melhorar uma interface, classe abstrata ou outro contrato para permitir implementações substituíveis sem depender de detalhes concretos.
- Generalizar classes ou métodos por tipos, por exemplo com generics, quando o mesmo algoritmo deve funcionar com diferentes tipos.
- Parametrizar comportamento por estratégia, callback ou função quando existirem variações reais de comportamento que possam compartilhar a mesma estrutura.
- Usar polimorfismo para permitir diferentes implementações sob um contrato comum.

Abstração deve esconder detalhes que não são relevantes ao contrato e permitir substituição de implementações. Parametrização deve evitar duplicação real, não antecipar possibilidades hipotéticas.

### 2.3 Componentização e modularização

- Encapsular uma responsabilidade coesa em um módulo ou componente com fronteira e interface compreensíveis.
- Favorecer baixo acoplamento, alta coesão, contratos explícitos e substituição/configuração quando fizerem sentido para o componente.
- Reutilizar o componente em mais de um consumidor ou demonstrar concretamente como ele atende a contextos distintos dentro do sistema.

Uma divisão de arquivos ou classes, por si só, não comprova componentização para reúso. Componentes são unidades autônomas, reutilizáveis e substituíveis, com interface definida e mínimo acoplamento.

Ao propor um componente, considerar também expor somente a interface necessária, documentar o contrato, testar isoladamente, evitar dependências desnecessárias e permitir configuração ou substituição sem quebrar consumidores. Independência de plataforma é desejável quando compatível com o propósito do componente, não um requisito artificial para toda classe utilitária.

### 2.4 Composição, delegação e dependência de abstrações

- Compor objetos ou delegar comportamento para reutilizar responsabilidades existentes, em vez de copiar sua implementação.
- Usar interfaces e injeção de dependência para reduzir dependência rígida de classes concretas quando isso permitir substituição ou reúso em outros contextos.
- Tratar herança como um mecanismo possível, não como evidência automática de bom reúso; verificar se a relação de subtipo e o comportamento substituível fazem sentido.

Em orientação a objetos, herança, interfaces e composição podem apoiar reúso. Dependência de abstrações, injeção de dependência e baixo acoplamento também podem aumentar flexibilidade e reutilização quando respondem a uma necessidade concreta.

### 2.5 Reúso de ativos existentes

Uma alteração pode promover reúso ao adotar uma biblioteca, API, framework ou módulo já disponível, desde que isso substitua uma implementação local apropriada e seja compatível com as dependências, licenças e convenções do projeto. A mera inclusão de uma dependência externa não basta para classificar a alteração como reúso bem-sucedido.

## 3. Padrões GoF

Os padrões GoF (Gang of Four) são parte explícita deste referencial. Padrões de projeto são soluções reutilizáveis para problemas recorrentes de design orientado a objetos. Gamma et al. (1994) apresentam o catálogo GoF; sua classificação por propósito é:

- **Criacionais:** Abstract Factory, Builder, Factory Method, Prototype e Singleton.
- **Estruturais:** Adapter, Bridge, Composite, Decorator, Facade, Flyweight e Proxy.
- **Comportamentais:** Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method e Visitor.

Para classificar uma refatoração como GoF, o agente deve informar o nome do padrão, seu propósito e a evidência de que o problema e o contexto encontrados no projeto correspondem à intenção do padrão. A semelhança superficial de nomes ou estruturas não é suficiente. A justificativa deve registrar intenção/problema, contexto, solução, participantes/colaborações e consequências.

**Não introduzir um padrão por obrigação.** Padrões podem adicionar classes e camadas, reduzir legibilidade ou aumentar complexidade quando aplicados sem propósito. Uma solução simples e coesa pode ser preferível; se nenhum padrão GoF se encaixar, o agente deve registrar “nenhum padrão GoF”.

### Referência GoF

Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley.

## 4. Casos que não devem ser classificados automaticamente como reúso

- Renomear, reformatar ou mover código sem criar uso compartilhado, generalização ou ativo reutilizável.
- Extrair uma função/método para um único ponto de chamada sem remover duplicação nem criar uma abstração de uso concreto. Marcar, no máximo, como potencial de reúso e explicar a evidência.
- Acrescentar uma interface, camada, dependência ou padrão sem resolver um problema recorrente demonstrado no código.
- Aplicar herança, composição, generics ou um padrão GoF apenas por preferência estilística.
- Aumentar acoplamento ou espalhar duplicação sem justificar o ganho de reúso.
- Alegar redução de complexidade ou acoplamento como prova suficiente de reúso. Essas medidas descrevem propriedades estruturais; a classificação também precisa explicar qual ativo ou comportamento se tornou compartilhável.

Essas exclusões evitam classificar como reúso mudanças ad hoc, redundantes ou sem contexto, e evitam aplicar padrões de maneira automática.

## 5. Evidências e classificação no relatório do code-agent

Para cada refatoração implementada, o relatório deve registrar:

1. Identificador e resumo da mudança.
2. Prática(s) de reúso aplicável(is), usando as categorias deste documento.
3. Problema e contexto observados antes da mudança, com caminhos de arquivos e símbolos relevantes.
4. Como a implementação torna o comportamento ou ativo reutilizável; indicar os pontos de uso existentes. Se houver apenas potencial de reúso, rotular explicitamente dessa forma.
5. Padrão GoF, se aplicável, com nome e justificativa contextual; caso contrário, registrar “nenhum padrão GoF”.
6. Consequências relevantes para coesão, acoplamento, complexidade, substituibilidade e manutenção.
7. Testes, builds e outras verificações executados, incluindo falhas ou verificações não realizadas.

O agente pode implementar **até 20 refatorações por modelo em cada repositório**; não deve criar mudanças artificiais para atingir o limite. As classificações no relatório são classificações produzidas pelo agente. A avaliação manual do estudo deve ser registrada separadamente.

## 6. Aplicação na pesquisa

Os agentes recebem acesso à codebase completa e identificam oportunidades por conta própria. Cada modelo pode implementar até 20 refatorações em cada repositório; o limite é máximo, não uma meta. Para cada mudança, o agente deve produzir o relatório descrito na seção anterior. As especificações detalhadas dos padrões GoF não são reproduzidas aqui; o agente deve identificar o nome e a intenção do padrão quando aplicável e justificar sua adequação ao problema observado, sem inventar estrutura ou participantes.

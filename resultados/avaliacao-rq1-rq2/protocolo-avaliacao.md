# Protocolo de avaliação independente de RQ1 e RQ2

**Versão 1.0.** Dois avaliadores examinam, de forma independente, as mesmas 12 intervenções. A unidade de análise é a intervenção numerada no relatório original, identificada por modelo, aplicativo e número. Os SHAs completos fixam as revisões pré e pós. As decisões do piloto servem para calibrar o protocolo. [Referencial de reúso](../../llms/REFERENCIAL_REUSO_SOFTWARE.md) · [Prompt de refatoração](../../llms/PROMPT_REFATORACAO.md)

## Material e independência

- Use exclusivamente sua ficha, [avaliador-1.csv](piloto/avaliador-1.csv) ou [avaliador-2.csv](piloto/avaliador-2.csv), e preserve o cabeçalho, a identificação do avaliador e a versão. Salve em UTF-8, com vírgula como delimitador. A [lista de casos](piloto/casos-piloto.csv) contém o mesmo material documental de partida.
- Leia o problema declarado e examine a revisão original. Em seguida, verifique o diff e consulte as práticas e o padrão GoF declarados para confrontá-los com o código. As declarações dos relatórios e a lista prévia de consumidores são pistas a conferir.
- As colunas `classificacao_estrutural` e `ressalvas_auditoria` ficam ocultas por células vazias em todo o material distribuído. Durante a primeira passagem, deixe a matriz integral e os pareceres anteriores para depois da entrega. Mantenha as fichas individuais separadas e evite discutir casos antes de ambos congelarem suas cópias.
- A ordenação dos grupos é Claude, GPT, Gemini e, dentro de cada modelo, AntennaPod, SeriesGuide, Nextcloud, Signal. Em cada grupo, a seleção priorizou uma classificação estrutural parcial, um conjunto de práticas declaradas ainda ausente do piloto, maior número de categorias, declaração de padrão GoF e menor número de intervenção, nessa ordem. Os conjuntos foram extraídos pelos códigos e rótulos canônicos da coluna de práticas, ignorando caixa e acentos. A lista fixa as chaves, sem identificar aos avaliadores quais itens satisfizeram cada prioridade.

## Julgamentos e vocabulários

| Campo | Como decidir e registrar |
|---|---|
| `status_revisao` | `pendente` enquanto a linha estiver vazia, `em andamento` ao iniciar o preenchimento, `concluída` após revisar todos os eixos. |
| `parecer_rq1` | `pertinente`, `potencial de reúso`, `não pertinente` ou `evidência insuficiente`. Localize no baseline lógica comum, variantes concretas ou um ativo disponível que possa substituir uma implementação local. Uma extração de uso único sem generalização ou substituição demonstrável pode sustentar potencial, conforme o referencial. |
| `parecer_implementacao_rq2` | `confirmada` quando implementação, símbolos e consumidores sustentam a descrição, `parcialmente confirmada` quando a solução existe com diferença de alcance ou descrição, `não confirmada` quando faltam evidências de implementação, `divergente` quando o código contradiz uma afirmação central. |
| `parecer_praticas_declaradas` | Registre um estado por código 2.1 a 2.5, na forma `código=estado`, separados por ` \| `. Estados válidos: `sustentada`, `não sustentada`, `evidência insuficiente`, `não declarada`. Use o último quando a categoria está ausente da declaração. |
| `praticas_adicionais` e `pratica_validada` | Liste em `praticas_adicionais` os códigos sustentados pelo código que o relatório não declarou. Em `pratica_validada`, reúna as declaradas sustentadas e as adicionais. Separe códigos por ` \| `. Use célula vazia quando a lista não se aplica. |
| `parecer_gof` e `padrao_gof_validado` | Compare intenção, problema, contexto, solução, participantes, colaborações e consequências. Use `adequado`, `inadequado`, `evidência insuficiente` ou `não declarado`. No padrão validado, use o nome canônico em inglês ou `nenhum` quando a ausência for sustentada. Deixe o padrão vazio quando não houver conclusão. |
| `status_compilacao` | `sucesso documentado`, `falha documentada` ou `sem evidência vinculada`. Registre apenas evidências existentes e associadas à revisão e à variante. |
| `status_comportamento` | `preservação sustentada no escopo verificado`, `diferença demonstrada` ou `evidência insuficiente`. Delimite o fluxo, contrato e escopo sustentados pela evidência. Uma compilação bem-sucedida sustenta compilabilidade. |
| `justificativa_avaliador` e `decisao_avaliador` | Justificativa obrigatória ao concluir. Identifique as razões de cada parecer, os limites de cobertura e o que faltou localizar quando houver evidência insuficiente. A decisão textual geral é opcional, pois os pareceres estruturados registram as decisões por eixo. |

Para as práticas, procure **2.1** regra comum com uso compartilhado, **2.2** variações reais atendidas por abstração ou parametrização, **2.3** componente coeso com fronteira e usos concretos, **2.4** composição, delegação ou dependência de abstração com substituição ou reúso demonstrável, e **2.5** adoção de ativo disponível em substituição apropriada à implementação local. Mudanças de nomes, movimentações e alterações de métricas, isoladamente, são insuficientes. [Critérios e exclusões do referencial](../../llms/REFERENCIAL_REUSO_SOFTWARE.md)

## Referências obrigatórias para concluir

- `evidencia_baseline`: uma referência por linha, em `SHA | caminho | símbolo | localização`, usando o SHA original. Exigida quando há parecer de RQ1 diferente de evidência insuficiente.
- `evidencia_diff_consumidores`: mesmo formato, com SHA original ou pós. Indique linhas ou hunk e a relação do símbolo com o consumidor. Exigida para conclusão estrutural com evidência identificada, julgamento de prática sustentada ou não sustentada, prática adicional ou conclusão sobre o padrão. Para implementação não confirmada sem outra evidência estrutural, registre na justificativa os pontos examinados e a lacuna.
- `evidencia_funcional`: uma referência por linha, em `SHA pós | artefato | variante ou fluxo | resultado e localização`. Obrigatória se houver sucesso ou falha documentada de compilação, preservação sustentada ou diferença demonstrada. Sem artefato ou evidência vinculada, use os estados de insuficiência ou de ausência de vínculo e explique a lacuna na justificativa.
- Se um formato de referência não se aplicar por falta de evidência, deixe a célula vazia e explique o motivo. Uma linha concluída exige os pareceres por dimensão, os cinco estados de práticas e justificativa. O validador confere formato e consistência formal. A suficiência e a interpretação das evidências ficam a cargo dos avaliadores.

## Revisão em dupla e adjudicação

1. Cada avaliador termina a primeira passagem, valida e congela sua própria ficha antes da comparação.
2. Compare os dois registros por dimensão e por código de prática. Revele as ressalvas estruturais anteriores depois do congelamento, caso contribuam para verificar os trechos citados.
3. Registre uma linha por dimensão em disputa em [adjudicacao.csv](piloto/adjudicacao.csv). Para divergência por prática, identifique a dimensão com o código. Preserve os dois pareceres, as referências e o estado da divergência, que pode ser `pendente`, `consenso` ou `encaminhada`. Identifique o responsável quando houver resolução. Em caso de impasse, encaminhe a um terceiro avaliador, se disponível, ou mantenha a pendência explícita.
4. Se o piloto revelar ambiguidade no protocolo, documente uma nova versão e peça que ambos reapliquem a regra aos casos atingidos. Preserve as decisões pré-consenso e as versões anteriores.

## Validação

A partir da raiz do repositório, rode o comando correspondente à sua ficha:

```text
python -B resultados/avaliacao-rq1-rq2/validar_avaliacoes.py resultados/avaliacao-rq1-rq2/piloto/avaliador-1.csv --avaliador avaliador-1
python -B resultados/avaliacao-rq1-rq2/validar_avaliacoes.py resultados/avaliacao-rq1-rq2/piloto/avaliador-2.csv --avaliador avaliador-2
```

Para conferir a entrega inicial sem avaliações, acrescente `--inicial`. O validador abre a ficha e a matriz somente para leitura e exige as 12 chaves do piloto. A matriz de origem possui [validação própria](validar_matriz.py).

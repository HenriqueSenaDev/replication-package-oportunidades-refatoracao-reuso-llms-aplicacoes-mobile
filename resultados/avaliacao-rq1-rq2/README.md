# Matriz para avaliação independente de RQ1 e RQ2

A [matriz inicial](matriz-intervencoes.csv) organiza 149 intervenções declaradas por três modelos em quatro aplicativos Android. A unidade de análise é a intervenção numerada no relatório original, identificada por modelo, aplicativo e número. Ambos os SHAs completos constam de cada linha. Uma intervenção pode envolver vários arquivos, símbolos, consumidores e práticas.

| Modelo | AntennaPod | SeriesGuide | Nextcloud Android | Signal Android | Total |
|---|---:|---:|---:|---:|---:|
| Claude Opus 5.5 | 9 | 11 | 11 | 9 | 40 |
| GPT-6.1 Sol Extra High | 8 | 6 | 10 | 8 | 32 |
| Gemini 4 Neon High | 20 | 19 | 19 | 19 | 77 |

## Fontes e interpretação das colunas

- Os quatro relatórios Claude e os quatro relatórios GPT são os blobs `RELATORIO_REFATORACAO.md` dos commits pós indicados na matriz. Os índices apontam para os blobs exatos. [Claude](../pos-refatoracao/CLAUDE-OPUS-5.5/README.md) · [GPT](../pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/README.md)
- As fontes Gemini são os quatro PDFs na pasta de relatórios, com aplicativo e SHA no cabeçalho. [AntennaPod](../pos-refatoracao/Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon-AntennaPod.pdf) · [SeriesGuide](../pos-refatoracao/Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon-SeriesGuide.pdf) · [Nextcloud](../pos-refatoracao/Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon%20nextcloud%20android.pdf) · [Signal](../pos-refatoracao/Gemini-4-Neon-High/relatorios/Relat%C3%B3rio%20neon%20Signal-Android.pdf)
- `problema_original`, `objetivo_reuso`, `pratica_declarada`, `padrao_gof_declarado` e `arquivos_simbolos` vêm das seções correspondentes dos relatórios. Espaços e marcação foram normalizados para leitura em planilha. O delimitador ` | ` separa práticas declaradas na mesma célula. Uma declaração explícita de ausência de padrão GoF é preservada como texto. Uma célula vazia indica falta de informação na fonte.
- `consumidores_identificados` registra os usos encontrados nas auditorias do Claude e do Gemini e nas conferências dos diffs do GPT. Alguns registros citam exemplos ou agrupam consumidores da mesma família. A coluna descreve evidência estrutural e pode incluir chamadas internas, herança e adoção de um ativo já existente.
- `classificacao_estrutural` preserva os pareceres anteriores. Para o GPT, a classificação dos 32 itens vem da síntese da auditoria fornecida pelo estudo. Os quatro relatórios originais estão disponíveis, e os consumidores foram conferidos nos diffs. A tabela detalhada da auditoria anterior do GPT não foi localizada no repositório. `ressalvas_auditoria` explicita a fonte e as quatro diferenças documentais, além da falha de compilação de Gemini/Nextcloud R14.

## Classificações e limites

| Classificação | Critério estrutural | Registros |
|---|---|---:|
| Confirmada | Implementação, símbolos e consumidores compatíveis com a descrição auditada | 145 |
| Parcialmente confirmada | Implementação identificada, com diferença documentada de alcance ou descrição | 4 |
| Não confirmada | Evidência insuficiente para identificar a implementação | 0 |
| Divergente | O código contradiz um elemento central da descrição | 0 |

As contagens descrevem o corpus e a correspondência com os commits. A pertinência da oportunidade, a categoria da prática, a adequação do padrão GoF e a correção funcional exigem avaliação própria. A falha em Gemini/Nextcloud R14 é evidência de compilação da revisão original e está documentada separadamente na linha que registra sua implementação estrutural. [Extrato técnico da compilação](../pos-refatoracao/Gemini-4-Neon-High/falha-compilacao-nextcloud-r14.md)

## Avaliação independente

1. Preserve esta matriz inicial e trabalhe em uma cópia por avaliador.
2. Para RQ1, examine o problema e as evidências no baseline. Aplique o referencial de reúso do estudo para julgar a oportunidade e classificar cada prática sustentada. Registre casos com evidência insuficiente e intervenções com múltiplas práticas. [Referencial](../../llms/REFERENCIAL_REUSO_SOFTWARE.md)
3. Para RQ2, confronte o diff com a descrição e examine os consumidores e o efeito da alteração. Use evidências de compilação ou de execução apenas quando estiverem disponíveis e vinculadas à revisão e ao fluxo. Registre a decisão, as práticas e o padrão validados pelo avaliador, com a justificativa e os símbolos ou trechos que a sustentam.
4. Compare as decisões independentes e registre a resolução das divergências segundo o protocolo do estudo. Os quatro campos humanos permanecem vazios na matriz inicial.

## Validação do CSV inicial

A partir da raiz do repositório, execute:

```text
python resultados/avaliacao-rq1-rq2/validar_matriz.py
```

O script usa a biblioteca padrão do Python e abre o CSV somente para leitura. Aceita um caminho de entrada opcional. Confere as 17 colunas, as 149 chaves e sua numeração por modelo e aplicativo, a presença e o formato dos SHAs, as classificações, as cinco ressalvas obrigatórias e os quatro campos humanos vazios. Use-o na matriz inicial, antes do preenchimento das cópias de revisão.

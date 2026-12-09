# Reúso de software em aplicativos Android

Esta pesquisa investiga como modelos de linguagem identificam e implementam oportunidades de reúso de software em aplicativos Android desenvolvidos em Java e Kotlin. Os objetos de estudo são os projetos de código aberto AntennaPod, SeriesGuide, Nextcloud Android e Signal Android.

O repositório reúne procedimentos, ferramentas, métricas extraídas e materiais para a execução da pesquisa.

## Projetos analisados

A tabela apresenta a quantidade de linhas de código (LOC, do inglês *Lines of Code*) por linguagem em cada projeto. As branches foram consultadas em 24/11/2026, e os commits fixam as versões analisadas.

| Projeto | Branch | Commit | Java (LOC) | Kotlin (LOC) |
| --- | --- | --- | ---: | ---: |
| SeriesGuide | `main` | `d80704ab561a411d17c9454330930281265b72b8` | 11.047 | 61.894 |
| AntennaPod | `master` | `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc` | 67.006 | 926 |
| Nextcloud Android | `master` | `846e22f76c10b2b156c5f9f3145d8643b85dbc79` | 27.459 | 111.443 |
| Signal Android | `main` | `2dd57038758b7630c028dcfd5eaf4e27acc0b11a` | 169.561 | 584.412 |

A contagem abrange arquivos `.java` e `.kt` rastreados pelo Git, incluindo testes, exemplos e outras variantes. Linhas em branco e linhas compostas apenas por comentários são excluídas; linhas que contêm código e comentário são contadas.

Os valores foram obtidos com o script [contar_linhas.py](contar_linhas.py), usando Python 3 e Pygments 2.17.2. Para reproduzi-los, coloque os clones completos na pasta `repositorios/`, mantenha os arquivos das cópias de trabalho sem alterações nos commits indicados e execute, na raiz deste repositório:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install Pygments==2.17.2
.venv/bin/python contar_linhas.py
```

## Ferramentas

Consulte [FERRAMENTAS.md](FERRAMENTAS.md) para conhecer e instalar as ferramentas de análise utilizadas na pesquisa.

## Métricas estáticas

Consulte [METRICAS_ESTATICAS.md](METRICAS_ESTATICAS.md) para conhecer as métricas, seus objetivos e as ferramentas utilizadas.

## Reprodução do estudo

1. **Prepare as ferramentas e os projetos.** Instale as versões indicadas em [FERRAMENTAS.md](FERRAMENTAS.md). O [guia de extração](metricas-estaticas/GUIA_DE_EXTRACAO.md) apresenta os comandos para clonar os projetos completos e fixar os commits originais da tabela acima, além dos requisitos para compilação.
2. **Execute as refatorações.** Siga o [guia de refatoração com agentes](llms/GUIA_DE_REFATORACAO.md), usando o [prompt](llms/PROMPT_REFATORACAO.md) e o [referencial de reúso](llms/REFERENCIAL_REUSO_SOFTWARE.md). Cada agente trabalha em uma cópia independente de um projeto por vez, a partir do commit original. Durante essa etapa, não deve compilar, executar testes ou extrair métricas.
3. **Extraia as métricas antes e depois.** Siga o [guia de extração](metricas-estaticas/GUIA_DE_EXTRACAO.md) e as instruções específicas de [AntennaPod](especificidades/antennapod.md), [SeriesGuide](especificidades/seriesguide.md), [Nextcloud Android](especificidades/nextcloud.md) e [Signal Android](especificidades/signal.md). Para analisar uma versão refatorada, use o respectivo commit indicado nos resultados e preserve separadamente as saídas de cada versão. A extração CodeQL exige compilar as fontes; essa compilação ocorre após a execução do agente.
4. **Avalie as refatorações.** Consulte os relatórios dos agentes e use o [modelo e o guia de avaliação humana](resultados/avaliacao-humana/README.md) para classificar as intervenções independentemente, em um CSV por projeto e LLM. Para responder às questões de pesquisa com essas classificações, siga o [guia de análise](resultados/avaliacao-humana/GUIA_DE_ANALISE.md).

## Resultados

O [índice de resultados](resultados/README.md) apresenta as medições anteriores às refatorações e sua organização por ferramenta. Os commits refatorados e os relatórios estão identificados por modelo:

- [GPT-6.1 Sol Extra High](resultados/pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/README.md)
- [Claude Opus 5.5](resultados/pos-refatoracao/CLAUDE-OPUS-5.5/README.md)
- [Gemini 4 Neon High](resultados/pos-refatoracao/Gemini-4-Neon-High/README.md)

Para comparar os resultados, observe as variantes e os escopos de cada ferramenta, conforme os documentos de resultados e de especificidades.

# Reúso de software em aplicativos Android

Esta pesquisa investiga como modelos de linguagem identificam e implementam oportunidades de reúso de software em aplicativos Android desenvolvidos em Java e Kotlin. Os objetos de estudo são os projetos de código aberto AntennaPod, SeriesGuide, Nextcloud Android e Signal Android.

O pacote de replicação reúne os protocolos, as versões dos aplicativos, os relatórios de refatoração e os dados usados nas análises. O estudo compara Claude Opus 5.5, GPT-6.1 Sol Extra High e Gemini 4 Neon High nos quatro aplicativos listados abaixo.

## Navegação do pacote

- [Protocolos, prompt e referencial de reúso](llms/) · [Procedimentos por aplicativo](especificidades/)
- [Dados pré e pós-refatoração e índices dos modelos](resultados/README.md)
- [RQ1 e RQ2: matriz inicial, protocolo e piloto de avaliação independente](resultados/avaliacao-rq1-rq2/README.md)
- [RQ3: tabela consolidada](resultados/consolidacao-rq3/rq3-consolidado.csv) · [Limitações e proveniência](resultados/consolidacao-rq3/rq3-limitacoes.md)
- [Guia de extração](metricas-estaticas/GUIA_DE_EXTRACAO.md) · [Reprodução da análise local da RQ3 com os dados existentes](metricas-estaticas/scripts/rq3/README.md)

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

# RQ3 — Resultados e discussão preliminar

A análise abrange dez das doze combinações planejadas entre modelos e aplicativos. A unidade de análise é o arquivo Java/Kotlin pareado para a complexidade ciclomática e o tipo alterado com correspondência inequívoca para o acoplamento. Em cada par, o delta é a medida pós-refatoração menos a medida pré-refatoração. Os resultados caracterizam as unidades alteradas que puderam ser comparadas. As tabelas preservam o denominador de cada combinação, pois os modelos modificaram conjuntos de unidades de tamanhos diferentes.

## Complexidade ciclomática

O delta líquido foi negativo em nove das dez combinações observadas. No AntennaPod, por exemplo, o Gemini apresentou delta de −215, com redução em 53/86 arquivos (61,6%), enquanto o Claude apresentou delta de −77, com redução em 24/31 (77,4%). O maior decréscimo líquido do Gemini ocorreu em um recorte maior, ao passo que a maior proporção de reduções nesse exemplo ocorreu no recorte do Claude. No SeriesGuide, o GPT apresentou sete reduções e sete aumentos em 17 pares, com delta líquido de −7. O saldo negativo, nesse caso, decorre da magnitude das mudanças e não de uma frequência maior de reduções.

O Signal foi o caso de divergência de direção entre os dois modelos observados. No Claude, 48/53 arquivos mantiveram a complexidade (90,6%), cinco aumentaram e o saldo foi +7. No GPT, 22/27 reduziram a complexidade (81,5%) e o saldo foi −64. Ambos os resultados SonarQube são utilizáveis como descrição dos respectivos diffs. A desigualdade dos conjuntos de arquivos limita a interpretação como comparação do desempenho dos modelos.

As adições e remoções devem ser apresentadas junto às mudanças pareadas. No AntennaPod, por exemplo, os 20 arquivos adicionados pelo Gemini somaram 167 pontos de complexidade no pós e não integram o delta de −215 dos arquivos existentes pareados. Essa distinção impede interpretar a variação local pareada como uma medida da complexidade total introduzida ou eliminada.

## Acoplamento direto total

Entre as seis combinações com resultados Claude validados ou Gemini disponíveis, cinco tiveram saldo negativo. A exceção foi Claude/Signal (+4), com manutenção em 40/62 tipos (64,5%). No AntennaPod, Claude e Gemini apresentaram redução em 21/32 (65,6%) e 64/104 tipos (61,5%), respectivamente, com deltas líquidos de −60 e −198. Como na complexidade, as magnitudes agregadas devem ser lidas junto aos denominadores e às proporções.

Os resultados provisórios do GPT sugerem saldos negativos no AntennaPod (−22), no SeriesGuide (−6) e no Signal (−10), e positivo no Nextcloud (+11). No Nextcloud, 12/17 tipos aumentaram o acoplamento total (70,6%), apesar de a complexidade ciclomática ter reduzido em 15/17 arquivos (88,2%). As duas proporções têm unidades distintas e descrevem tendências paralelas no recorte, sem estabelecer que um mesmo tipo ou arquivo apresentou os dois efeitos.

## Acoplamento direto a código-fonte

Entre as seis combinações Claude e Gemini observadas, quatro tiveram saldo negativo. Os dois aumentos líquidos ocorreram em Claude/Nextcloud (+16) e Claude/Signal (+29). No Nextcloud, o aumento do acoplamento a código-fonte coexistiu com redução do acoplamento total (−8) e da complexidade (−22). No Signal, 29/62 tipos do Claude aumentaram o acoplamento a código-fonte (46,8%) e os demais 33 mantiveram a medida.

Uma redução líquida também pode coexistir com mais tipos em aumento. No AntennaPod Gemini, 36/104 tipos aumentaram e 31/104 reduziram o acoplamento a código-fonte. Ainda assim, o saldo foi −27, pois a soma das reduções superou a soma dos aumentos em magnitude. No GPT/Signal, o resultado provisório apresenta redução líquida no acoplamento total (−10) e aumento líquido no acoplamento a código-fonte (+8), com aumento desta última medida em 8/27 tipos (29,6%). Em conjunto, esses casos mostram que as duas métricas de acoplamento precisam ser discutidas separadamente.

## Resposta descritiva à RQ3

As refatorações estiveram associadas a reduções líquidas de complexidade na maior parte dos recortes observados. As reduções de acoplamento total também foram frequentes entre as combinações Claude e Gemini disponíveis. Já o acoplamento a código-fonte teve direção menos uniforme, inclusive em recortes com redução das outras métricas. As evidências sustentam uma resposta condicionada ao aplicativo, à métrica e ao conjunto de unidades alteradas e pareadas. A análise não sustenta um ranking entre modelos nem atribuição de efeitos a refatorações individuais.

Para integração ao Overleaf, a tabela principal pode apresentar a complexidade dos dez recortes e o acoplamento Claude/Gemini dos seis recortes disponíveis, com notas sobre cobertura e correspondência. Se exibido, o acoplamento GPT deve ficar identificado como provisório em cada linha ou em tabela separada. No Signal, explicite que o Claude integrou o suplemento `wire-handler/lib` e o GPT usou apenas a captura principal em ambos os lados. Mantenha Gemini/Nextcloud e Gemini/Signal como pendentes. Ao arredondar os percentuais para uma casa decimal, preserve as contagens e os denominadores. [Tabela consolidada](rq3-consolidado.csv) · [Proporções](rq3-proporcoes.csv) · [Limitações e cobertura](rq3-limitacoes.md)

# RQ3 — Como a complexidade e o acoplamento variaram no conjunto analisado?

A análise segue o [guia de análise](../avaliacao-humana/GUIA_DE_ANALISE.md) e usa as extrações listadas no [índice geral de resultados](../README.md). Compara os totais pré e pós do escopo analisado por ferramenta, projeto, modelo e linguagem. Cada célula apresenta **pré → pós (Δ)**, com **Δ = pós − pré**. Os totais incluem os efeitos de adições e remoções de código.

O SonarQube mede a complexidade do código de produção. No CodeQL, foram somadas as colunas de acoplamento dos registros de origem Java e Kotlin, incluindo os testes capturados pela variante. O acoplamento a código-fonte é um subconjunto do acoplamento total. [Definições das métricas](../../METRICAS_ESTATICAS.md).

### Totais por projeto

| Modelo | Projeto | Complexidade ciclomática | Acoplamento direto total | Acoplamento a código-fonte |
| --- | --- | --- | --- | --- |
| GPT | AntennaPod | 11.409 → 11.408 (−1) | 15.649 → 15.645 (−4) | 7.039 → 7.034 (−5) |
| GPT | SeriesGuide | 8.952 → 8.951 (−1) | 13.979 → 13.986 (+7) | 5.474 → 5.476 (+2) |
| GPT | Nextcloud Android | 16.930 → 16.886 (−44) | 26.883 → 26.899 (+16) | 10.088 → 10.100 (+12) |
| GPT | Signal Android | 89.913 → 89.866 (−47) | 186.176 → 186.181 (+5) | 89.978 → 89.985 (+7) |
| Claude | AntennaPod | 11.409 → 11.365 (−44) | 15.649 → 15.609 (−40) | 7.039 → 7.040 (+1) |
| Claude | SeriesGuide | 8.952 → 8.916 (−36) | 13.979 → 14.018 (+39) | 5.474 → 5.483 (+9) |
| Claude | Nextcloud Android | 16.930 → 16.930 (0) | 26.883 → 26.901 (+18) | 10.088 → 10.116 (+28) |
| Claude | Signal Android | 89.913 → 89.920 (+7) | 186.190 → 186.269 (+79) | 89.981 → 90.011 (+30) |
| Gemini | AntennaPod | 11.409 → 11.361 (−48) | 15.649 → 15.575 (−74) | 7.039 → 7.068 (+29) |
| Gemini | SeriesGuide | 8.952 → 8.863 (−89) | 13.979 → 13.958 (−21) | 5.474 → 5.426 (−48) |
| Gemini | Nextcloud Android | 16.930 → — | 26.883 → — | 10.088 → — |
| Gemini | Signal Android | 89.913 → — | 186.190 → — | 89.981 → — |

### Detalhamento por linguagem

| Modelo | Projeto | Linguagem | Complexidade ciclomática | Acoplamento direto total | Acoplamento a código-fonte |
| --- | --- | --- | --- | --- | --- |
| GPT | AntennaPod | Java | 11.344 → 11.343 (−1) | 15.445 → 15.441 (−4) | 6.990 → 6.985 (−5) |
| GPT | AntennaPod | Kotlin | 65 → 65 (0) | 204 → 204 (0) | 49 → 49 (0) |
| GPT | SeriesGuide | Java | 2.134 → 2.134 (0) | 1.554 → 1.554 (0) | 422 → 422 (0) |
| GPT | SeriesGuide | Kotlin | 6.818 → 6.817 (−1) | 12.425 → 12.432 (+7) | 5.052 → 5.054 (+2) |
| GPT | Nextcloud Android | Java | 4.334 → 4.334 (0) | 4.110 → 4.110 (0) | 1.485 → 1.485 (0) |
| GPT | Nextcloud Android | Kotlin | 12.596 → 12.552 (−44) | 22.773 → 22.789 (+16) | 8.603 → 8.615 (+12) |
| GPT | Signal Android | Java | 32.133 → 32.132 (−1) | 46.355 → 46.355 (0) | 25.717 → 25.717 (0) |
| GPT | Signal Android | Kotlin | 57.780 → 57.734 (−46) | 139.821 → 139.826 (+5) | 64.261 → 64.268 (+7) |
| Claude | AntennaPod | Java | 11.344 → 11.300 (−44) | 15.445 → 15.405 (−40) | 6.990 → 6.991 (+1) |
| Claude | AntennaPod | Kotlin | 65 → 65 (0) | 204 → 204 (0) | 49 → 49 (0) |
| Claude | SeriesGuide | Java | 2.134 → 2.134 (0) | 1.554 → 1.554 (0) | 422 → 422 (0) |
| Claude | SeriesGuide | Kotlin | 6.818 → 6.782 (−36) | 12.425 → 12.464 (+39) | 5.052 → 5.061 (+9) |
| Claude | Nextcloud Android | Java | 4.334 → 4.339 (+5) | 4.110 → 4.120 (+10) | 1.485 → 1.496 (+11) |
| Claude | Nextcloud Android | Kotlin | 12.596 → 12.591 (−5) | 22.773 → 22.781 (+8) | 8.603 → 8.620 (+17) |
| Claude | Signal Android | Java | 32.133 → 32.137 (+4) | 46.355 → 46.359 (+4) | 25.717 → 25.732 (+15) |
| Claude | Signal Android | Kotlin | 57.780 → 57.783 (+3) | 139.835 → 139.910 (+75) | 64.264 → 64.279 (+15) |
| Gemini | AntennaPod | Java | 11.344 → 11.294 (−50) | 15.445 → 15.356 (−89) | 6.990 → 7.015 (+25) |
| Gemini | AntennaPod | Kotlin | 65 → 67 (+2) | 204 → 219 (+15) | 49 → 53 (+4) |
| Gemini | SeriesGuide | Java | 2.134 → 2.134 (0) | 1.554 → 1.554 (0) | 422 → 422 (0) |
| Gemini | SeriesGuide | Kotlin | 6.818 → 6.729 (−89) | 12.425 → 12.404 (−21) | 5.052 → 5.004 (−48) |
| Gemini | Nextcloud Android | Java | 4.334 → — | 4.110 → — | 1.485 → — |
| Gemini | Nextcloud Android | Kotlin | 12.596 → — | 22.773 → — | 8.603 → — |
| Gemini | Signal Android | Java | 32.133 → — | 46.355 → — | 25.717 → — |
| Gemini | Signal Android | Kotlin | 57.780 → — | 139.835 → — | 64.264 → — |

### Leitura dos resultados

A complexidade total teve **8 reduções, 1 aumento e 1 sem variação** nas 10 comparações com dados. No SeriesGuide, o Gemini apresentou a maior redução de complexidade entre os recortes medidos (−89). No AntennaPod, o Gemini reduziu a complexidade em 48 pontos.

Nos 6 recortes de Claude e Gemini com CodeQL, o acoplamento total apresentou **3 reduções, 3 aumentos e 0 sem variação**. O acoplamento a código-fonte apresentou **1 redução, 5 aumentos e 0 sem variação**. No Nextcloud, o Claude teve delta de +18 no acoplamento total e de +28 no acoplamento a código-fonte. Os totais descrevem o projeto no escopo de cada coleta.

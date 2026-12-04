# Comparação de Métricas Estáticas — Baseline vs. Neon

Comparação descritiva das métricas coletadas antes (`resultados/pre-refatoracao/`) e depois (`resultados/pos-refatoracao/neon/`) das refatorações do modelo `neon`.

| Projeto | Ferramenta | Métrica | Linguagem | Antes | Depois | Diferença | % | Status |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| AntennaPod | LOC (contar_linhas) | `loc` | Java | 67.006 | 66.210 | -796 | -1.19% | ok |
| AntennaPod | LOC (contar_linhas) | `loc` | Kotlin | 926 | 897 | -29 | -3.13% | ok |
| AntennaPod | LOC (contar_linhas) | `loc` | Total | 67.932 | 67.107 | -825 | -1.21% | ok |
| AntennaPod | SonarQube | `complexidade_ciclomatica` | Java | 11.344 | 11.294 | -50 | -0.44% | ok |
| AntennaPod | SonarQube | `complexidade_ciclomatica` | Kotlin | 65 | 67 | +2 | +3.08% | ok |
| AntennaPod | SonarQube | `complexidade_ciclomatica` | Total | 11.409 | 11.361 | -48 | -0.42% | ok |
| AntennaPod | CodeQL | `tipos_origem` | Java | 1.968 | 1.990 | +22 | +1.12% | ok |
| AntennaPod | CodeQL | `tipos_origem` | Kotlin | 30 | 33 | +3 | +10.00% | ok |
| AntennaPod | CodeQL | `tipos_origem` | Total | 1.998 | 2.023 | +25 | +1.25% | ok |
| AntennaPod | CodeQL | `acoplamento_total` | Java | 15.445 | 15.356 | -89 | -0.58% | ok |
| AntennaPod | CodeQL | `acoplamento_total` | Kotlin | 204 | 219 | +15 | +7.35% | ok |
| AntennaPod | CodeQL | `acoplamento_total` | Total | 15.649 | 15.575 | -74 | -0.47% | ok |
| AntennaPod | CodeQL | `acoplamento_codigo_fonte` | Java | 6.990 | 7.015 | +25 | +0.36% | ok |
| AntennaPod | CodeQL | `acoplamento_codigo_fonte` | Kotlin | 49 | 53 | +4 | +8.16% | ok |
| AntennaPod | CodeQL | `acoplamento_codigo_fonte` | Total | 7.039 | 7.068 | +29 | +0.41% | ok |
| SeriesGuide | LOC (contar_linhas) | `loc` | Java | 11.047 | 11.047 | 0 | +0.00% | ok |
| SeriesGuide | LOC (contar_linhas) | `loc` | Kotlin | 61.894 | 61.565 | -329 | -0.53% | ok |
| SeriesGuide | LOC (contar_linhas) | `loc` | Total | 72.941 | 72.612 | -329 | -0.45% | ok |
| SeriesGuide | SonarQube | `complexidade_ciclomatica` | Java | 2.134 | 2.134 | 0 | +0.00% | ok |
| SeriesGuide | SonarQube | `complexidade_ciclomatica` | Kotlin | 6.818 | 6.729 | -89 | -1.31% | ok |
| SeriesGuide | SonarQube | `complexidade_ciclomatica` | Total | 8.952 | 8.863 | -89 | -0.99% | ok |
| SeriesGuide | CodeQL | `tipos_origem` | Java | 226 | 226 | 0 | +0.00% | ok |
| SeriesGuide | CodeQL | `tipos_origem` | Kotlin | 1.420 | 1.438 | +18 | +1.27% | ok |
| SeriesGuide | CodeQL | `tipos_origem` | Total | 1.646 | 1.664 | +18 | +1.09% | ok |
| SeriesGuide | CodeQL | `acoplamento_total` | Java | 1.554 | 1.554 | 0 | +0.00% | ok |
| SeriesGuide | CodeQL | `acoplamento_total` | Kotlin | 12.425 | 12.404 | -21 | -0.17% | ok |
| SeriesGuide | CodeQL | `acoplamento_total` | Total | 13.979 | 13.958 | -21 | -0.15% | ok |
| SeriesGuide | CodeQL | `acoplamento_codigo_fonte` | Java | 422 | 422 | 0 | +0.00% | ok |
| SeriesGuide | CodeQL | `acoplamento_codigo_fonte` | Kotlin | 5.052 | 5.004 | -48 | -0.95% | ok |
| SeriesGuide | CodeQL | `acoplamento_codigo_fonte` | Total | 5.474 | 5.426 | -48 | -0.88% | ok |
| Nextcloud Android | LOC (contar_linhas) | `loc` | Java | 27.459 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | LOC (contar_linhas) | `loc` | Kotlin | 111.443 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | LOC (contar_linhas) | `loc` | Total | 138.902 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | SonarQube | `complexidade_ciclomatica` | Java | 4.334 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | SonarQube | `complexidade_ciclomatica` | Kotlin | 12.596 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | SonarQube | `complexidade_ciclomatica` | Total | 16.930 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `tipos_origem` | Java | 442 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `tipos_origem` | Kotlin | 2.295 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `tipos_origem` | Total | 2.737 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_total` | Java | 4.110 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_total` | Kotlin | 22.773 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_total` | Total | 26.883 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_codigo_fonte` | Java | 1.485 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_codigo_fonte` | Kotlin | 8.603 | n/d | n/d | n/d | não coletada |
| Nextcloud Android | CodeQL | `acoplamento_codigo_fonte` | Total | 10.088 | n/d | n/d | n/d | não coletada |
| Signal Android | LOC (contar_linhas) | `loc` | Java | 169.561 | n/d | n/d | n/d | não coletada |
| Signal Android | LOC (contar_linhas) | `loc` | Kotlin | 584.412 | n/d | n/d | n/d | não coletada |
| Signal Android | LOC (contar_linhas) | `loc` | Total | 753.973 | n/d | n/d | n/d | não coletada |
| Signal Android | SonarQube | `complexidade_ciclomatica` | Java | 32.133 | n/d | n/d | n/d | não coletada |
| Signal Android | SonarQube | `complexidade_ciclomatica` | Kotlin | 57.780 | n/d | n/d | n/d | não coletada |
| Signal Android | SonarQube | `complexidade_ciclomatica` | Total | 89.913 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `tipos_origem` | Java | 6.123 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `tipos_origem` | Kotlin | 15.707 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `tipos_origem` | Total | 21.830 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_total` | Java | 46.355 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_total` | Kotlin | 139.821 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_total` | Total | 186.176 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_codigo_fonte` | Java | 25.717 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_codigo_fonte` | Kotlin | 64.261 | n/d | n/d | n/d | não coletada |
| Signal Android | CodeQL | `acoplamento_codigo_fonte` | Total | 89.978 | n/d | n/d | n/d | não coletada |

## Conferência por segunda via

Todos os totais foram recalculados por uma segunda via independente:

- Sonar baseline AntennaPod: JSON == CSV (11344 Java, 65 Kotlin)
- Sonar neon AntennaPod: JSON == CSV (11294 Java, 67 Kotlin)
- CodeQL baseline AntennaPod: DictReader == csv.reader (tipos=1998, total=15649, fonte=7039)
- CodeQL neon AntennaPod: DictReader == csv.reader (tipos=2023, total=15575, fonte=7068)
- Sonar baseline SeriesGuide: JSON == CSV (2134 Java, 6818 Kotlin)
- Sonar neon SeriesGuide: JSON == CSV (2134 Java, 6729 Kotlin)
- CodeQL baseline SeriesGuide: DictReader == csv.reader (tipos=1646, total=13979, fonte=5474)
- CodeQL neon SeriesGuide: DictReader == csv.reader (tipos=1664, total=13958, fonte=5426)
- Sonar baseline Nextcloud Android: JSON == CSV (4334 Java, 12596 Kotlin)
- CodeQL baseline Nextcloud Android: DictReader == csv.reader (tipos=2737, total=26883, fonte=10088)
- Sonar baseline Signal Android: JSON == CSV (32133 Java, 57780 Kotlin)
- CodeQL baseline Signal Android: DictReader == csv.reader (tipos=21830, total=186176, fonte=89978)

## Notas de escopo

- **LOC:** baseline medido com Pygments `2.17.2`; coleta `neon` medida com Pygments `2.19.2` usando a mesma lógica léxica.
- **SonarQube:** mede apenas arquivos de produção; testes são excluídos das métricas de complexidade.
- **CodeQL:** inclui fontes de produção e de teste compiladas nas tarefas selecionadas; somas agregam contagens por tipo de origem (não pares únicos).
- **Nextcloud Android e Signal Android:** coleta `neon` marcada como `não coletada` (adiada nesta rodada a pedido do usuário).

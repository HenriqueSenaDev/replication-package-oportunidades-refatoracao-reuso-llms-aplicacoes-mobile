# Análise local da RQ3

Execute os comandos na raiz do pacote com Python, Tree-sitter 0.27.0, tree-sitter-java 0.23.5 e tree-sitter-kotlin 1.1.0. Para desenhar figuras, instale também Matplotlib 3.11.2. Os scripts usam os CSVs já extraídos.

Os arquivos de configuração definem modelo, projetos, nomes dos clones, commits, variante SonarQube e caminhos dos CSVs e metadados. Os caminhos das métricas são relativos à raiz do pacote. O nome do clone é relativo ao primeiro argumento do exportador. O analisador aceita um diretório novo de saída e, opcionalmente, outro diretório novo de auditoria com `--auditoria`.

O exportador exige os objetos Git dos dois commits e verifica se o baseline é o único pai imediato do pós. Se o histórico divergir, interrompa para documentar a topologia e definir o intervalo antes de comparar. O diff usa detecção Git de renomes com limiar de 50% e ignora diferenças exclusivas de CR no fim de linha. O exportador lê o conteúdo diretamente dos blobs.

### Integridade dos arquivos de origem

Os campos `sha256_entradas` e `sha256_diff` registram os bytes usados na análise descrita em cada manifesto. Esses hashes históricos preservam a referência aos arquivos da execução e, por si sós, não comprovam a proveniência das capturas CodeQL. Um checkout que converta finais de linha entre LF e CRLF pode produzir um SHA-256 diferente mesmo quando os registros CSV ou JSON são os mesmos. Para investigar uma divergência, compare primeiro os bytes sem conversão. Se a diferença se limitar aos finais de linha, registre a variante de checkout e o hash local separadamente, preservando o hash histórico.

Nos quatro projetos GPT, os resultados de acoplamento CodeQL permanecem provisórios por falta de vínculo conclusivo entre a exportação histórica, o commit, a consulta, as tarefas e a base de captura. No Signal, a análise GPT usa as exportações principais no pré e no pós. A análise Claude inclui o suplemento `wire-handler/lib` nos dois lados.

## Piloto Gemini/AntennaPod

Use um clone bare com os dois commits disponíveis e com o nome indicado na configuração. Use destinos novos para o JSON e os resultados.

```bash
git clone --bare --filter=blob:none https://github.com/Emilly-Pinheiro/AntennaPod.git ferramentas/rq3-antennapod-gemini.git
python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas ferramentas/rq3-gemini-antennapod-diff.json --config metricas-estaticas/scripts/rq3/gemini-antennapod.json
python metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-gemini-antennapod-diff.json ferramentas/rq3-gemini-antennapod-reproducao --config metricas-estaticas/scripts/rq3/gemini-antennapod.json --sem-figuras
```

O analisador verifica commit, variante e estado SonarQube, usando apenas as linhas de produção no pareamento por caminho. No CodeQL, a configuração seleciona o CSV normalizado de cada captura. Confira sua proveniência nos metadados de coleta. Os pares de tipos dependem de evidência sintática e unicidade mútua. Casos ambíguos, adições e ausências permanecem nas auditorias. Uma métrica vazia fica fora do cálculo daquela métrica. Zero em um delta pareado representa manutenção. O JSON de proveniência registra os hashes SHA-256 do diff e das entradas.

## Gemini/SeriesGuide

```bash
git clone --bare --single-branch --branch neon/seriesguide https://github.com/Emilly-Pinheiro/SeriesGuide.git ferramentas/rq3-seriesguide-gemini.git
python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas ferramentas/rq3-gemini-seriesguide-diff.json --config metricas-estaticas/scripts/rq3/gemini-seriesguide.json
python metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-gemini-seriesguide-diff.json ferramentas/rq3-gemini-seriesguide-reproducao --config metricas-estaticas/scripts/rq3/gemini-seriesguide.json --sem-figuras
```

Para conferir a auditoria suplementar de `.kts`, selecione nos CSVs SonarQube pré e pós os caminhos com essa extensão e compare com o diff Git completo. Os seis caminhos têm `complexity` vazia nos dois lados e nenhum aparece no diff.

## Claude/AntennaPod e Claude/SeriesGuide

Execute o bloco para os dois aplicativos ou selecione um no `for`. Cada análise usa sua própria configuração e um destino novo de reprodução.

```bash
git clone --bare https://github.com/Layssaoliveira26/AntennaPod.git ferramentas/rq3-antennapod-claude.git
git clone --bare https://github.com/Layssaoliveira26/SeriesGuide.git ferramentas/rq3-seriesguide-claude.git
for app in antennapod seriesguide; do
  config="metricas-estaticas/scripts/rq3/claude-${app}.json"
  diff="ferramentas/rq3-claude-${app}-diff-reproduzido.json"
  python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas "$diff" --config "$config" &&
    python metricas-estaticas/scripts/analisar_rq3_claude.py "$diff" "ferramentas/rq3-claude-${app}-reproducao" --config "$config" --sem-figuras
done
```

## GPT/AntennaPod e GPT/SeriesGuide

```bash
git clone --bare https://github.com/HenriqueSenaDev/AntennaPod.git ferramentas/rq3-antennapod-gpt.git
git clone --bare https://github.com/HenriqueSenaDev/SeriesGuide.git ferramentas/rq3-seriesguide-gpt.git
for app in antennapod seriesguide; do
  config="metricas-estaticas/scripts/rq3/gpt-${app}.json"
  diff="ferramentas/rq3-gpt-${app}-diff-reproduzido.json"
  python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas "$diff" --config "$config" &&
    python metricas-estaticas/scripts/analisar_rq3_claude.py "$diff" "ferramentas/rq3-gpt-${app}-reproducao" --config "$config" --sem-figuras
done
```

Os deltas CodeQL são provisórios porque a captura pós não tem documentação suficiente para confirmar o vínculo entre o CSV, o commit, a consulta e as tarefas executadas. Para reproduzir a auditoria suplementar do SeriesGuide, confira os seis caminhos `.kts` de complexidade vazia nos dois CSVs SonarQube e sua ausência no diff Git completo.

## GPT/Nextcloud

```bash
git init --bare ferramentas/rq3-nextcloud-gpt-objetos.git
git -C ferramentas/rq3-nextcloud-gpt-objetos.git fetch --no-tags --depth=2 https://github.com/HenriqueSenaDev/android.git 289da3da2c34a1f9dd1f0e974401ca11777c774f
python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas ferramentas/rq3-gpt-nextcloud-diff-reproduzido.json --config metricas-estaticas/scripts/rq3/gpt-nextcloud.json
python metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-gpt-nextcloud-diff-reproduzido.json ferramentas/rq3-gpt-nextcloud-reproducao --config metricas-estaticas/scripts/rq3/gpt-nextcloud.json --sem-figuras
```

Consulte a [auditoria de proveniência das capturas CodeQL do GPT](../../../resultados/pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/proveniencia-codeql.md) antes de comparar os deltas provisórios com outros modelos.

## GPT/Signal

A configuração abaixo seleciona as exportações CodeQL principais pré e pós, ambas sem o suplemento `wire-handler/lib`. Os deltas CodeQL são provisórios. A checagem de escopo e o parecer para os quatro aplicativos estão no [relatório GPT/Signal](../../../resultados/pos-refatoracao/GPT-6.1_SOL_EXTRA_HIGH/comparacao/rq3/signal/relatorio.md).

```bash
git init --bare ferramentas/rq3-signal-gpt-objetos.git
git -C ferramentas/rq3-signal-gpt-objetos.git fetch --no-tags --depth=2 https://github.com/HenriqueSenaDev/Signal-Android.git 2db9c3324019c24da474f5fb9035e4206e8813ed
python metricas-estaticas/scripts/exportar_diffs_rq3.py ferramentas ferramentas/rq3-gpt-signal-diff-reproduzido.json --config metricas-estaticas/scripts/rq3/gpt-signal.json
python metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-gpt-signal-diff-reproduzido.json ferramentas/rq3-gpt-signal-reproducao --config metricas-estaticas/scripts/rq3/gpt-signal.json --sem-figuras
```

## Regressão Claude

Use o JSON de diffs arquivado localmente ou exporte outro a partir dos clones Claude configurados, com os objetos pré e pós disponíveis. O analisador preserva a configuração Claude como padrão.

```bash
python metricas-estaticas/scripts/exportar_diffs_rq3.py repositorios ferramentas/rq3-claude-diffs-reproduzidos.json --config metricas-estaticas/scripts/rq3/claude.json
python metricas-estaticas/scripts/analisar_rq3_claude.py ferramentas/rq3-claude-diffs-reproduzidos.json ferramentas/rq3-regressao-reproduzida --sem-figuras
python metricas-estaticas/scripts/rq3/verificar_regressao.py ferramentas/rq3-regressao-reproduzida/resumo.csv
```

`claude-referencia.csv` é a cópia do resumo publicado antes da generalização. O verificador compara as seis chaves projeto–métrica e todas as colunas do resumo, incluindo direções, deltas líquidos e somas de magnitudes.

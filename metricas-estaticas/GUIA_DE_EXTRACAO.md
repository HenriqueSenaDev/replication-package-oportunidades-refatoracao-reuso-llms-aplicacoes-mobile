# Guia de extração de métricas estáticas

Execute os comandos a partir da raiz do repositório da pesquisa, salvo indicação contrária. Instale as ferramentas conforme [FERRAMENTAS.md](../FERRAMENTAS.md). Cada projeto tem tarefas e configurações próprias: consulte [AntennaPod](../especificidades/antennapod.md), [SeriesGuide](../especificidades/seriesguide.md), [Nextcloud Android](../especificidades/nextcloud.md) ou [Signal Android](../especificidades/signal.md) antes de iniciar sua extração.

## 1. Obter os projetos

Os comandos abaixo criam clones completos e fixam os commits usados na coleta. Execute-os apenas se os respectivos destinos ainda não existirem:

```bash
mkdir -p repositorios
git clone https://github.com/UweTrottmann/SeriesGuide.git repositorios/SeriesGuide
git clone https://github.com/AntennaPod/AntennaPod.git repositorios/AntennaPod
git clone https://github.com/nextcloud/android.git repositorios/nextcloud-android
git clone https://github.com/signalapp/Signal-Android.git repositorios/Signal-Android
git -C repositorios/SeriesGuide switch --detach d80704ab561a411d17c9454330930281265b72b8
git -C repositorios/AntennaPod switch --detach f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc
git -C repositorios/nextcloud-android switch --detach 846e22f76c10b2b156c5f9f3145d8643b85dbc79
git -C repositorios/Signal-Android switch --detach 2dd57038758b7630c028dcfd5eaf4e27acc0b11a
```

As compilações da coleta usaram JDK 21 e os Gradle Wrappers dos projetos. Instale os componentes Android e aceite as licenças exigidas conforme o documento de especificidades de cada projeto. Execute um projeto por vez.

Se necessário, limite o paralelismo com `--max-workers=N` nos comandos Gradle e `--threads=N` nos comandos CodeQL, substituindo `N` pela quantidade desejada. No script de compilação do Signal, a opção Gradle pode ser acrescentada a `COMMON_ARGS`.

## 2. CodeQL — criar a base

Uma **base CodeQL** é um diretório que reúne os dados extraídos das fontes e das relações entre elementos do código, além de um arquivo com fontes capturadas. A consulta de acoplamento lê essa base; ela precisa estar finalizada antes da consulta.

Para Java e Kotlin, o comando `codeql database create` inicia a captura, executa o comando Gradle informado em `--command` e finaliza a base. Os compiladores devem efetivamente executar durante a captura. Em particular, a extração de Kotlin nesta pesquisa exige compilação; fontes que não forem compiladas nas tarefas selecionadas podem ficar fora da base.

**A compilação e a criação da base são específicas de cada projeto.** Use o comando completo e as adaptações do respectivo documento de especificidades. A pasta de destino da base precisa ser nova; não escolha uma pasta que contenha resultados anteriores. Os documentos também indicam quando usar `--rerun-tasks` para evitar que tarefas recuperadas de cache deixem de ser observadas.

- [Criar a base do AntennaPod](../especificidades/antennapod.md#codeql--criar-a-base)
- [Criar a base do SeriesGuide](../especificidades/seriesguide.md#codeql--criar-a-base)
- [Criar a base do Nextcloud Android](../especificidades/nextcloud.md#codeql--criar-a-base)
- [Criar a base do Signal Android](../especificidades/signal.md#codeql--criar-a-base)

## 3. CodeQL — consultar e exportar

Após finalizar a base, execute a [consulta de acoplamento](consultas/acoplamento/acoplamento.ql). O primeiro comando avalia a consulta e grava um arquivo BQRS; o segundo converte o resultado para CSV. Em seguida, o [script de normalização](scripts/normalizar_csv_codeql.py) cria outro CSV com caminhos relativos ao clone.

Os comandos abaixo são um **exemplo para o AntennaPod**, usando a base registrada na coleta. Para outro projeto, substitua os caminhos da base, do clone e dos arquivos de resultado pelos indicados no respectivo documento de especificidades:

```bash
ferramentas/codeql/codeql query run metricas-estaticas/consultas/acoplamento/acoplamento.ql \
  --database=resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes \
  --output=resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-acoplamento.bqrs

ferramentas/codeql/codeql bqrs decode --format=csv \
  --output=resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-acoplamento.csv \
  resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-acoplamento.bqrs

python3 metricas-estaticas/scripts/normalizar_csv_codeql.py repositorios/AntennaPod \
  resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-acoplamento.csv \
  resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-acoplamento-relativo.csv
```

O CSV bruto contém caminhos absolutos da máquina; o CSV normalizado é apropriado para compartilhar. Preserve os resultados existentes ou escolha novos nomes ao repetir a análise.

## 4. CodeQL — verificar a cobertura de arquivos

O [script de auditoria](scripts/auditar_cobertura_codeql.py) compara os arquivos Java e Kotlin rastreados no clone com os arquivos de fontes da base. O comando abaixo é um **exemplo para o AntennaPod**; para outro projeto, ajuste os caminhos do clone e da base:

```bash
python3 metricas-estaticas/scripts/auditar_cobertura_codeql.py \
  repositorios/AntennaPod \
  resultados/pre-refatoracao/metricas-estaticas/code-ql/antennapod/antennapod-master-playdebug-com-testes/src.zip
```

A presença de um arquivo no arquivo de fontes não comprova, sozinha, que todos os seus elementos foram extraídos semanticamente sem erros. Avalie as ausências conforme a variante e os módulos selecionados.

## 5. SonarQube — iniciar o servidor e preparar o acesso

Se o servidor já foi criado conforme as instruções de instalação, inicie-o e confira seu estado:

```bash
docker start sonar-research
curl -s http://127.0.0.1:9000/api/system/status
```

Aguarde o estado `UP`. No terminal em que executará a análise, informe o token criado na interface do servidor e defina o caminho do SonarScanner CLI instalado conforme o guia de ferramentas:

```bash
read -r -s -p 'SONAR_TOKEN: ' SONAR_TOKEN
echo
export SONAR_TOKEN
export SONAR_SCANNER="$PWD/ferramentas/sonar-scanner-7.2.0.5079-linux-x64/bin/sonar-scanner"
```

## 6. SonarQube — analisar o projeto

Antes de executar o scanner, compile as fontes necessárias conforme o documento de especificidades do projeto. A análise Java precisa dos bytecodes produzidos pela compilação. Cada projeto tem variante, tarefas e configurações próprias; o SeriesGuide usa o scanner Gradle, enquanto os demais usam o SonarScanner CLI. Portanto, use o comando correspondente no documento do projeto, a partir do diretório indicado nele:

- [Analisar o AntennaPod](../especificidades/antennapod.md#sonarqube--executar-a-análise)
- [Analisar o SeriesGuide](../especificidades/seriesguide.md#sonarqube--compilar-e-analisar)
- [Analisar o Nextcloud Android](../especificidades/nextcloud.md#sonarqube--compilar-e-analisar)
- [Analisar o Signal Android](../especificidades/signal.md#sonarqube--compilar-e-analisar)

O scanner envia o relatório ao servidor; aguarde também a tarefa de processamento do servidor terminar com `SUCCESS`. O identificador dessa tarefa aparece na saída do scanner e no arquivo `report-task.txt` gerado pela análise. Registre os avisos relevantes nos metadados da execução.

## 7. SonarQube — exportar os resultados

O [script de exportação SonarQube](scripts/exportar_resultados_sonar.py) consulta o servidor e gera um CSV com medidas por arquivo, um resumo por linguagem e arquivos JSON com componentes e metadados. Use-o somente após confirmar `SUCCESS` e com o token definido no ambiente. O script exige a chave do projeto, o identificador da tarefa, o commit, a variante, a versão do scanner e o prefixo dos arquivos de saída; esses valores variam por projeto e por execução. O argumento `--log` é opcional; sem ele, avisos não são extraídos automaticamente.

Para consultar os argumentos disponíveis, execute:

```bash
python3 metricas-estaticas/scripts/exportar_resultados_sonar.py --help
```

O script consulta as medidas atuais da chave informada; confirme que elas pertencem à análise que deseja exportar antes de usá-lo. Os resultados já coletados estão em `resultados/pre-refatoracao/metricas-estaticas/sonar-qube/`. Para uma nova execução, guarde separadamente o identificador da tarefa, a chave e os demais parâmetros junto aos resultados para torná-la reproduzível.

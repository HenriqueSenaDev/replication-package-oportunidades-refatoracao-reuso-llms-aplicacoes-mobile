# Ferramentas de análise

As ferramentas abaixo foram utilizadas para extrair métricas de código Java e Kotlin dos projetos estudados. As versões são as usadas na coleta original, para auxiliar sua reprodução.

| Ferramenta | Versão | Uso na pesquisa |
| --- | --- | --- |
| SonarQube Community Build | 26.11.0.134175 | Complexidade ciclomática do código de produção. |
| CodeQL CLI | 2.27.6 | Dependências diretas por tipo, usadas como medida de acoplamento. |

As instruções de terminal abaixo foram preparadas para **Linux x86-64**. Execute os comandos a partir da raiz deste repositório, salvo indicação contrária.

## SonarQube

O SonarQube funciona como um servidor local. Nesta pesquisa, ele foi executado em um container Docker; o SonarScanner envia a análise dos projetos para esse servidor.

### 1. Instale o Docker

Instale o [Docker Engine](https://docs.docker.com/engine/install/) e confirme que o serviço está em execução:

```bash
docker version
```

### 2. Baixe e inicie o servidor

O comando abaixo baixa a imagem caso ela ainda não esteja disponível e cria o container `sonar-research`:

```bash
docker run -d --name sonar-research --restart unless-stopped \
  --publish 127.0.0.1:9000:9000 --memory=4g --cpus=2 \
  --volume sonar-research-data:/opt/sonarqube/data \
  --volume sonar-research-extensions:/opt/sonarqube/extensions \
  --volume sonar-research-logs:/opt/sonarqube/logs \
  sonarqube:26.11.0.134175-community
```

Os volumes preservam os dados do servidor entre reinicializações. Caso o container já exista, inicie-o com `docker start sonar-research`. Aguarde o servidor ficar disponível em [http://127.0.0.1:9000](http://127.0.0.1:9000). No primeiro acesso, siga as instruções da interface para configurar a senha administrativa e criar um token de análise; mantenha o token fora dos arquivos do repositório.

Para verificar se o servidor está pronto:

```bash
curl -s http://127.0.0.1:9000/api/system/status
```

O campo `status` deve indicar `UP`. Para detalhes e requisitos do container, consulte a [documentação oficial do SonarQube](https://docs.sonarsource.com/sonarqube-community-build/server-installation/from-docker-image/set-up-and-start-container).

### 3. Baixe o SonarScanner CLI

O SonarScanner CLI **7.2.0.5079** foi utilizado na coleta das métricas. Com `curl` e `unzip` instalados, execute:

```bash
mkdir -p ferramentas
curl -fL \
  https://binaries.sonarsource.com/Distribution/sonar-scanner-cli/sonar-scanner-cli-7.2.0.5079-linux-x64.zip \
  -o /tmp/sonar-scanner-cli-7.2.0.5079-linux-x64.zip
unzip -q /tmp/sonar-scanner-cli-7.2.0.5079-linux-x64.zip -d ferramentas
ferramentas/sonar-scanner-7.2.0.5079-linux-x64/bin/sonar-scanner --version
```

O **SonarScanner for Gradle 7.3.1.8318** também foi utilizado na pesquisa; ele é configurado pelo Gradle e não exige a instalação do SonarScanner CLI.

## CodeQL

O CodeQL CLI cria bases de análise a partir dos projetos. Uma consulta própria da pesquisa usa essas bases para medir dependências diretas entre tipos Java e Kotlin.

### 1. Baixe e extraia o bundle

O bundle **2.27.6** inclui o CLI e as bibliotecas CodeQL. Para os comandos abaixo, instale `curl`, `tar` e `zstd` no sistema:

```bash
mkdir -p ferramentas
curl -fL \
  https://github.com/github/codeql-action/releases/download/codeql-bundle-v2.27.6/codeql-bundle-java-linux64.tar.zst \
  -o /tmp/codeql-bundle-java-linux64.tar.zst
```

Confira o SHA-256 do arquivo baixado:

```bash
echo '8682d0809eb607a4f08bd2038bde129463908bb8465dda9ae3f790b45b84e599  /tmp/codeql-bundle-java-linux64.tar.zst' | sha256sum -c -
```

Após a verificação retornar `OK`, extraia o bundle e confira a versão:

```bash
tar --use-compress-program=unzstd -xf /tmp/codeql-bundle-java-linux64.tar.zst -C ferramentas
ferramentas/codeql/codeql version
```

Consulte a [documentação oficial de instalação do CodeQL CLI](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/scan-from-the-command-line/set-up-codeql-cli) e os [termos de uso do bundle](https://github.com/github/codeql-action/releases/tag/codeql-bundle-v2.27.6).

## Particularidades dos projetos

A pasta `especificidades/` será criada na raiz do repositório para reunir as particularidades e os procedimentos de cada projeto. Para extrair Kotlin com o CodeQL, é necessário compilar as fontes selecionadas durante a criação da base.

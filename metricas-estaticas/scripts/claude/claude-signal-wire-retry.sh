#!/usr/bin/env bash
set -euo pipefail
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd -- "$script_dir/../../.." && pwd)
metrics="${CLAUDE_METRICAS:-$root/resultados/pos-refatoracao/CLAUDE-OPUS-5.5/metricas-estaticas}"
base="${CLAUDE_WORKSPACE:-$HOME/projetos/replication-package-oportunidades-refatoracao-reuso-llms-aplicacoes-mobile}"
clone="$base/repositorios/Signal-Android-claude-opus-5.5"
commit=2404e3769584de985a6e17e17c6ad8529daf9e2d
test "$(git -C "$clone" rev-parse HEAD)" = "$commit"
test -z "$(git -C "$clone" status --porcelain)"
output="$metrics/code-ql/signal"
prefix="$output/signal-pos-claude-opus-5.5-playproddebug"
codeql="$base/ferramentas/codeql/codeql"
scripts="$root/metricas-estaticas/scripts"
work="$base/ferramentas/claude-signal-codeql"
main="${CLAUDE_SIGNAL_MAIN_DB:-$work/run.LZRcm5nk/main}"
grep -qx 'finalised: true' "$main/codeql-database.yml"
test -s "$prefix-acoplamento-relativo.csv"
test ! -e "$prefix-acoplamento-relativo-com-wire-handler.csv"
run=$(mktemp -d "$work/wire-retry.XXXXXXXX")
copy="$run/source"
mkdir "$copy"
git -C "$clone" archive "$commit" gradle gradlew wire-handler | tar -x -C "$copy"

python3 - "$copy/gradle/verification-metadata.xml" "$output/wire-handler-artefatos-verificados.csv" <<'PY'
import csv
import hashlib
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

metadata, output = map(Path, sys.argv[1:])
components_to_verify = (
    ("org.checkerframework", "checker-qual", "3.37.0", ("jar", "module")),
    ("com.google.errorprone", "error_prone_annotations", "2.21.1", ("jar",)),
    ("com.google.guava", "guava", "32.1.3-jre", ("jar", "module")),
)

def fetch(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()

tree = ET.parse(metadata)
namespace = tree.getroot().tag.split("}")[0] + "}"
ET.register_namespace("", namespace[1:-1])
components = tree.getroot().find(f"{namespace}components")
cache = Path.home() / ".gradle/caches/modules-2/files-2.1"
records = []
for group, name, version, extensions in components_to_verify:
    coordinates = dict(group=group, name=name, version=version)
    component = next((node for node in components if all(node.get(k) == v for k, v in coordinates.items())), None)
    if component is None:
        component = ET.SubElement(components, f"{namespace}component", coordinates)
    for extension in extensions:
        filename = f"{name}-{version}.{extension}"
        url = f"https://repo.maven.apache.org/maven2/{group.replace('.', '/')}/{name}/{version}/{filename}"
        published = fetch(url)
        sha1 = fetch(url + ".sha1").decode("ascii").split()[0].lower()
        if hashlib.sha1(published).hexdigest() != sha1:
            raise ValueError(f"Checksum publicado divergente: {filename}")
        directory = cache / group / name / version
        cached = directory / sha1 / filename
        if not cached.exists():
            cached = directory / sha1.lstrip("0") / filename
        if cached.read_bytes() != published:
            raise ValueError(f"Cache Gradle diferente da distribuição: {filename}")
        digest = hashlib.sha256(published).hexdigest()
        artifact = next((node for node in component if node.get("name") == filename), None)
        if artifact is None:
            artifact = ET.SubElement(component, f"{namespace}artifact", name=filename)
        if artifact.find(f"{namespace}sha256") is not None:
            raise ValueError(f"Já existe SHA-256 declarado: {filename}")
        ET.SubElement(artifact, f"{namespace}sha256", value=digest, origin="Maven Central")
        records.append((group, name, version, filename, digest, url))
ET.indent(tree)
tree.write(metadata, encoding="UTF-8", xml_declaration=True)
header = ("grupo", "artefato", "versao", "arquivo", "sha256", "origem")
if output.exists():
    with output.open(encoding="utf-8", newline="") as stream:
        if list(map(tuple, csv.reader(stream))) != [header, *records]:
            raise ValueError("O registro de verificação existente diverge")
else:
    with output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(records)
PY

cd "$copy"
export ANDROID_HOME=~/Android/Sdk
wire="$run/db"
artifact="$prefix-wire-handler"
"$codeql" database create "$wire" --source-root="$copy" --language=java-kotlin --ram=2500 --threads=2 \
  --command='bash wire-handler/gradlew -p wire-handler --no-daemon --max-workers=2 --no-build-cache --rerun-tasks -Pkotlin.compiler.execution.strategy=in-process :lib:compileKotlin' \
  2>&1 | tee "$output/wire-codeql-database-create-$(basename "$run").log"
grep -qx 'finalised: true' "$wire/codeql-database.yml"
unzip -tq "$wire/src.zip"
"$codeql" query run "$root/metricas-estaticas/consultas/acoplamento/acoplamento.ql" \
  --database="$wire" --output="$artifact-acoplamento.bqrs" --threads=2 --ram=3000
"$codeql" bqrs decode --format=csv --output="$artifact-acoplamento.csv" "$artifact-acoplamento.bqrs"
python3 "$scripts/normalizar_csv_codeql.py" "$copy" "$artifact-acoplamento.csv" "$artifact-acoplamento-relativo.csv"
python3 "$scripts/auditar_cobertura_codeql.py" "$clone" "$wire/src.zip" > "$artifact-auditoria-cobertura.txt"

python3 - "$prefix" <<'PY'
import csv
import sys
from pathlib import Path

prefix = sys.argv[1]
def read(suffix):
    with Path(prefix + suffix).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)

header, main = read("-acoplamento-relativo.csv")
wire_header, wire = read("-wire-handler-acoplamento-relativo.csv")
if header != wire_header or not wire or any(not row["arquivo"].startswith("wire-handler/lib/") for row in wire):
    raise ValueError("Captura complementar ausente ou fora do escopo wire-handler/lib")
if {row["arquivo"] for row in main} & {row["arquivo"] for row in wire}:
    raise ValueError("Os caminhos das duas capturas se sobrepõem")
with Path(prefix + "-acoplamento-relativo-com-wire-handler.csv").open("x", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=header)
    writer.writeheader()
    writer.writerows(main + wire)
PY

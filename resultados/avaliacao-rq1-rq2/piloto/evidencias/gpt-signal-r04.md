# GPT-6.1 Sol Extra High · Signal Android · R4

Leitura escalar de cursores.

- Commit original `2dd57038758b7630c028dcfd5eaf4e27acc0b11a`.
- Commit pós-refatoração `2db9c3324019c24da474f5fb9035e4206e8813ed`.
- Consulta local em `ferramentas/rq3-signal-gpt-objetos.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `core/util/src/main/java/org/signal/core/util/CursorExtensions.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt) · [pós](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `core/util/src/main/java/org/signal/core/util/CursorExtensions.kt`

[pré:87](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L87) · [pré:90](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L90) · [pré:92](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L92) · [pré:100](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L100) · [pré:102](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L102) · [pré:110](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L110) · [pré:112](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L112) · [pré:121](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L121) · [pré:123](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L123) · [pré:131](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L131) · [pré:133](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L133) · [pré:141](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L141) · [pré:143](https://github.com/HenriqueSenaDev/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L143)

```
   87    return readToSingleLongOrNull() ?: defaultValue
   90  fun Cursor.readToSingleLongOrNull(): Long? {
   92      if (it.moveToFirst()) {
  100  fun <T> Cursor.readToSingleObject(serializer: BaseSerializer<T, Cursor, *>): T? {
  102      if (it.moveToFirst()) {
  110  fun <T> Cursor.readToSingleObject(mapper: (Cursor) -> T): T? {
  112      if (it.moveToFirst()) {
  121  fun Cursor.readToSingleInt(defaultValue: Int = 0): Int {
  123      if (it.moveToFirst()) {
  131  fun Cursor.readToSingleIntOrNull(): Int? {
  133      if (it.moveToFirst()) {
  141  fun Cursor.readToSingleBoolean(defaultValue: Boolean = false): Boolean {
  143      if (it.moveToFirst()) {
```

### 1. Pós · `core/util/src/main/java/org/signal/core/util/CursorExtensions.kt`

[pós:87](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L87) · [pós:90](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L90) · [pós:91](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L91) · [pós:94](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L94) · [pós:95](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L95) · [pós:98](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L98) · [pós:100](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L100) · [pós:109](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L109) · [pós:110](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L110) · [pós:113](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L113) · [pós:114](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L114) · [pós:117](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L117) · [pós:118](https://github.com/HenriqueSenaDev/Signal-Android/blob/2db9c3324019c24da474f5fb9035e4206e8813ed/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt#L118)

```
   87    return readToSingleLongOrNull() ?: defaultValue
   90  fun Cursor.readToSingleLongOrNull(): Long? {
   91    return readToSingleObject { it.getLongOrNull(0) }
   94  fun <T> Cursor.readToSingleObject(serializer: BaseSerializer<T, Cursor, *>): T? {
   95    return readToSingleObject { serializer.deserialize(it) }
   98  fun <T> Cursor.readToSingleObject(mapper: (Cursor) -> T): T? {
  100      if (it.moveToFirst()) {
  109  fun Cursor.readToSingleInt(defaultValue: Int = 0): Int {
  110    return readToSingleObject { it.getInt(0) } ?: defaultValue
  113  fun Cursor.readToSingleIntOrNull(): Int? {
  114    return readToSingleObject { it.getIntOrNull(0) }
  117  fun Cursor.readToSingleBoolean(defaultValue: Boolean = false): Boolean {
  118    return readToSingleObject { it.getInt(0) != 0 } ?: defaultValue
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `core/util/src/main/java/org/signal/core/util/CursorExtensions.kt`

```diff
diff --git a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt b/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt
index 6ef02c8..7cdd51b 100644
--- a/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt
+++ b/core/util/src/main/java/org/signal/core/util/CursorExtensions.kt
@@ -89,21 +89,9 @@ fun Cursor.readToSingleLong(defaultValue: Long = 0): Long {

 fun Cursor.readToSingleLongOrNull(): Long? {
-  return use {
-    if (it.moveToFirst()) {
-      it.getLongOrNull(0)
-    } else {
-      null
-    }
-  }
+  return readToSingleObject { it.getLongOrNull(0) }
 }

 fun <T> Cursor.readToSingleObject(serializer: BaseSerializer<T, Cursor, *>): T? {
-  return use {
-    if (it.moveToFirst()) {
-      serializer.deserialize(it)
-    } else {
-      null
-    }
-  }
+  return readToSingleObject { serializer.deserialize(it) }
 }

@@ -120,31 +108,13 @@ fun <T> Cursor.readToSingleObject(mapper: (Cursor) -> T): T? {
 @JvmOverloads
 fun Cursor.readToSingleInt(defaultValue: Int = 0): Int {
-  return use {
-    if (it.moveToFirst()) {
-      it.getInt(0)
-    } else {
-      defaultValue
-    }
-  }
+  return readToSingleObject { it.getInt(0) } ?: defaultValue
 }

 fun Cursor.readToSingleIntOrNull(): Int? {
-  return use {
-    if (it.moveToFirst()) {
-      it.getIntOrNull(0)
-    } else {
-      null
-    }
-  }
+  return readToSingleObject { it.getIntOrNull(0) }
 }

 fun Cursor.readToSingleBoolean(defaultValue: Boolean = false): Boolean {
-  return use {
-    if (it.moveToFirst()) {
-      it.getInt(0) != 0
-    } else {
-      defaultValue
-    }
-  }
+  return readToSingleObject { it.getInt(0) != 0 } ?: defaultValue
 }

@@ -152,10 +122,8 @@ fun Cursor.readToSingleBoolean(defaultValue: Boolean = false): Boolean {
 inline fun <T> Cursor.readToList(predicate: (T) -> Boolean = { true }, mapper: (Cursor) -> T): List<T> {
   val list = mutableListOf<T>()
-  use {
-    while (moveToNext()) {
-      val record = mapper(this)
-      if (predicate(record)) {
-        list += record
-      }
+  forEach { cursor ->
+    val record = mapper(cursor)
+    if (predicate(record)) {
+      list += record
     }
   }
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-signal-gpt-objetos.git" show "2dd57038758b7630c028dcfd5eaf4e27acc0b11a:core/util/src/main/java/org/signal/core/util/CursorExtensions.kt"
git -C "ferramentas/rq3-signal-gpt-objetos.git" show "2db9c3324019c24da474f5fb9035e4206e8813ed:core/util/src/main/java/org/signal/core/util/CursorExtensions.kt"
git -C "ferramentas/rq3-signal-gpt-objetos.git" diff --no-ext-diff 2dd57038758b7630c028dcfd5eaf4e27acc0b11a 2db9c3324019c24da474f5fb9035e4206e8813ed -- "core/util/src/main/java/org/signal/core/util/CursorExtensions.kt"
```

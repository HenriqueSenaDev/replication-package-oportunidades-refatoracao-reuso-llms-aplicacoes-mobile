# Gemini 4 Neon High · Signal Android · R3

Introspecção de esquema SQLite em migrações.

- Commit original `2dd57038758b7630c028dcfd5eaf4e27acc0b11a`.
- Commit pós-refatoração `88e33e9d302c491764852a77d1866f5cb8d7a07e`.
- Consulta local em `ferramentas/plano-gemini-Signal-Android.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `core/database/src/main/java/org/signal/core/database/SqlUtil.kt` | sem alteração entre os SHAs | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt` | modificado | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt` | modificado | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt` | modificado | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt` | modificado | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt` | modificado | pré · pós |
| `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt` | modificado | pré · pós |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `core/database/src/main/java/org/signal/core/database/SqlUtil.kt`

pré:35 · pré:81 · pré:145

```
   35    fun tableExists(db: SupportSQLiteDatabase, table: String): Boolean {
   81        } else if (columnExists(db, table, "_id")) {
  145    fun columnExists(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
```

### 1. Pós · `core/database/src/main/java/org/signal/core/database/SqlUtil.kt`

pós:35 · pós:81 · pós:145

```
   35    fun tableExists(db: SupportSQLiteDatabase, table: String): Boolean {
   81        } else if (columnExists(db, table, "_id")) {
  145    fun columnExists(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
```

### 2. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt`

pré:16 · pré:17 · pré:24

```
   16    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   17      if (columnMissing(db, "thread", "unread_self_mention_count")) {
   24    private fun columnMissing(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
```

### 2. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt`

pós:16 · pós:17

```
   16    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   17      if (!SqlUtil.columnExists(db, "thread", "unread_self_mention_count")) {
```

### 3. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt`

pré:12 · pré:13 · pré:17 · pré:21 · pré:25 · pré:30

```
   12    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   13      if (columnMissing(db, "primary_action_data")) {
   17      if (columnMissing(db, "secondary_action_data")) {
   21      if (columnMissing(db, "snoozed_at")) {
   25      if (columnMissing(db, "seen_count")) {
   30    private fun columnMissing(db: SupportSQLiteDatabase, column: String): Boolean {
```

### 3. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt`

pós:12 · pós:13 · pós:17 · pós:21 · pós:25

```
   12    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   13      if (!SqlUtil.columnExists(db, "remote_megaphone", "primary_action_data")) {
   17      if (!SqlUtil.columnExists(db, "remote_megaphone", "secondary_action_data")) {
   21      if (!SqlUtil.columnExists(db, "remote_megaphone", "snoozed_at")) {
   25      if (!SqlUtil.columnExists(db, "remote_megaphone", "seen_count")) {
```

### 4. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt`

pré:27 · pré:30 · pré:65

```
   27    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   30      if (!columnExists(db, "message", "from_recipient_id")) {
   65    private fun columnExists(db: SQLiteDatabase, table: String, column: String): Boolean {
```

### 4. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt`

pós:26 · pós:29

```
   26    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   29      if (!SqlUtil.columnExists(db, "message", "from_recipient_id")) {
```

### 5. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt`

pré:48 · pré:49 · pré:344

```
   48    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   49      if (columnExists(db, "message", "from_recipient_id")) {
  344    private fun columnExists(db: SQLiteDatabase, table: String, column: String): Boolean {
```

### 5. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt`

pós:48 · pós:49

```
   48    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   49      if (SqlUtil.columnExists(db, "message", "from_recipient_id")) {
```

### 6. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt`

pré:17 · pré:22 · pré:28

```
   17    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   22      if (!columnExists(db, "one_time_prekeys", "stale_timestamp")) {
   28    private fun columnExists(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
```

### 6. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt`

pós:17 · pós:22

```
   17    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   22      if (!SqlUtil.columnExists(db, "one_time_prekeys", "stale_timestamp")) {
```

### 7. Original · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt`

pré:25 · pré:87 · pré:88 · pré:89 · pré:106

```
   25    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   87      if (SqlUtil.tableExists(this, FTS_TABLE_NAME)) {
   88        val dataExists = SqlUtil.tableExists(this, "${FTS_TABLE_NAME}_data")
   89        val configExists = SqlUtil.tableExists(this, "${FTS_TABLE_NAME}_config")
  106    private fun SQLiteDatabase.tableExists(table: String): Boolean {
```

### 7. Pós · `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt`

pós:25 · pós:87 · pós:88 · pós:89

```
   25    override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
   87      if (SqlUtil.tableExists(this, FTS_TABLE_NAME)) {
   88        val dataExists = SqlUtil.tableExists(this, "${FTS_TABLE_NAME}_data")
   89        val configExists = SqlUtil.tableExists(this, "${FTS_TABLE_NAME}_config")
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 2. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt
index 3face44..d962b6f 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt
@@ -2,5 +2,5 @@ package org.thoughtcrime.securesms.database.helpers.migration

 import android.app.Application
-import androidx.sqlite.db.SupportSQLiteDatabase
+import org.signal.core.database.SqlUtil
 import org.signal.core.util.logging.Log
 import org.thoughtcrime.securesms.database.SQLiteDatabase
@@ -15,22 +15,8 @@ object V162_ThreadUnreadSelfMentionCountFixup : SignalDatabaseMigration {

   override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
-    if (columnMissing(db, "thread", "unread_self_mention_count")) {
+    if (!SqlUtil.columnExists(db, "thread", "unread_self_mention_count")) {
       Log.i(SignalDatabaseMigrations.TAG, "Fixing up thread table and unread_self_mention_count column")
       db.execSQL("ALTER TABLE thread ADD COLUMN unread_self_mention_count INTEGER DEFAULT 0")
     }
   }
-
-  @Suppress("SameParameterValue")
-  private fun columnMissing(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
-    db.query("PRAGMA table_info($table)", arrayOf()).use { cursor ->
-      val nameColumnIndex = cursor.getColumnIndexOrThrow("name")
-      while (cursor.moveToNext()) {
-        val name = cursor.getString(nameColumnIndex)
-        if (name == column) {
-          return false
-        }
-      }
-    }
-    return true
-  }
 }
```

### 3. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt
index 0580c4e..faca27d 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt
@@ -2,5 +2,5 @@ package org.thoughtcrime.securesms.database.helpers.migration

 import android.app.Application
-import androidx.sqlite.db.SupportSQLiteDatabase
+import org.signal.core.database.SqlUtil
 import org.thoughtcrime.securesms.database.SQLiteDatabase

@@ -11,32 +11,19 @@ import org.thoughtcrime.securesms.database.SQLiteDatabase
 object V163_RemoteMegaphoneSnoozeSupportMigration : SignalDatabaseMigration {
   override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
-    if (columnMissing(db, "primary_action_data")) {
+    if (!SqlUtil.columnExists(db, "remote_megaphone", "primary_action_data")) {
       db.execSQL("ALTER TABLE remote_megaphone ADD COLUMN primary_action_data TEXT DEFAULT NULL")
     }

-    if (columnMissing(db, "secondary_action_data")) {
+    if (!SqlUtil.columnExists(db, "remote_megaphone", "secondary_action_data")) {
       db.execSQL("ALTER TABLE remote_megaphone ADD COLUMN secondary_action_data TEXT DEFAULT NULL")
     }

-    if (columnMissing(db, "snoozed_at")) {
+    if (!SqlUtil.columnExists(db, "remote_megaphone", "snoozed_at")) {
       db.execSQL("ALTER TABLE remote_megaphone ADD COLUMN snoozed_at INTEGER DEFAULT 0")
     }

-    if (columnMissing(db, "seen_count")) {
+    if (!SqlUtil.columnExists(db, "remote_megaphone", "seen_count")) {
       db.execSQL("ALTER TABLE remote_megaphone ADD COLUMN seen_count INTEGER DEFAULT 0")
     }
   }
-
-  private fun columnMissing(db: SupportSQLiteDatabase, column: String): Boolean {
-    db.query("PRAGMA table_info(remote_megaphone)", arrayOf()).use { cursor ->
-      val nameColumnIndex = cursor.getColumnIndexOrThrow("name")
-      while (cursor.moveToNext()) {
-        val name = cursor.getString(nameColumnIndex)
-        if (name == column) {
-          return false
-        }
-      }
-    }
-    return true
-  }
 }
```

### 4. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt
index ff9d410..304494d 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt
@@ -2,8 +2,7 @@ package org.thoughtcrime.securesms.database.helpers.migration

 import android.app.Application
+import org.signal.core.database.SqlUtil
 import org.signal.core.util.Stopwatch
 import org.signal.core.util.logging.Log
-import org.signal.core.util.readToList
-import org.signal.core.util.requireNonNullString
 import org.thoughtcrime.securesms.database.SQLiteDatabase

@@ -28,5 +27,5 @@ object V186_ForeignKeyIndicesMigration : SignalDatabaseMigration {
     // This was added after a bug was found in V185 that resulted in it not being run for users who restored from backup.
     // In that case, this column would be missing, and the migration would fail. This is cleaned up in V188.
-    if (!columnExists(db, "message", "from_recipient_id")) {
+    if (!SqlUtil.columnExists(db, "message", "from_recipient_id")) {
       Log.w(TAG, "V185 wasn't run successfully! Skipping the migration for now. It'll run in V188.")
       return
@@ -62,9 +61,3 @@ object V186_ForeignKeyIndicesMigration : SignalDatabaseMigration {
     stopwatch.stop(TAG)
   }
-
-  private fun columnExists(db: SQLiteDatabase, table: String, column: String): Boolean {
-    return db.query("PRAGMA table_info($table)", arrayOf())
-      .readToList { it.requireNonNullString("name") }
-      .any { it == column }
-  }
 }
```

### 5. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt
index f3222d7..b822121 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt
@@ -47,5 +47,5 @@ object V188_FixMessageRecipientsAndEditMessageMigration : SignalDatabaseMigratio

   override fun migrate(context: Application, db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
-    if (columnExists(db, "message", "from_recipient_id")) {
+    if (SqlUtil.columnExists(db, "message", "from_recipient_id")) {
       Log.i(TAG, "Already performed the migration! No need to do this.")
       return
@@ -342,10 +342,4 @@ object V188_FixMessageRecipientsAndEditMessageMigration : SignalDatabaseMigratio
   }

-  private fun columnExists(db: SQLiteDatabase, table: String, column: String): Boolean {
-    return db.query("PRAGMA table_info($table)", arrayOf())
-      .readToList { it.requireNonNullString("name") }
-      .any { it == column }
-  }
-
   data class SqlItem(
     val type: String,
```

### 6. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt
index 7437cd1..d21d0ea 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt
@@ -7,5 +7,5 @@ package org.thoughtcrime.securesms.database.helpers.migration

 import android.app.Application
-import androidx.sqlite.db.SupportSQLiteDatabase
+import org.signal.core.database.SqlUtil
 import org.thoughtcrime.securesms.database.SQLiteDatabase

@@ -20,21 +20,8 @@ object V203_PreKeyStaleTimestamp : SignalDatabaseMigration {
     db.execSQL("DROP INDEX IF EXISTS message_thread_date_index")

-    if (!columnExists(db, "one_time_prekeys", "stale_timestamp")) {
+    if (!SqlUtil.columnExists(db, "one_time_prekeys", "stale_timestamp")) {
       db.execSQL("ALTER TABLE one_time_prekeys ADD COLUMN stale_timestamp INTEGER NOT NULL DEFAULT 0")
       db.execSQL("ALTER TABLE kyber_prekey ADD COLUMN stale_timestamp INTEGER NOT NULL DEFAULT 0")
     }
   }
-
-  private fun columnExists(db: SupportSQLiteDatabase, table: String, column: String): Boolean {
-    db.query("PRAGMA table_info($table)", arrayOf()).use { cursor ->
-      val nameColumnIndex = cursor.getColumnIndexOrThrow("name")
-      while (cursor.moveToNext()) {
-        val name = cursor.getString(nameColumnIndex)
-        if (name == column) {
-          return true
-        }
-      }
-    }
-    return false
-  }
 }
```

### 7. `app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt
index dcb9d1a..0198b6d 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt
@@ -103,9 +103,3 @@ object V265_FixFtsTriggers : SignalDatabaseMigration {
     }
   }
-
-  private fun SQLiteDatabase.tableExists(table: String): Boolean {
-    this.query("SELECT name FROM sqlite_master WHERE type=? AND name=?", arrayOf("table", table)).use { cursor ->
-      return cursor.moveToFirst()
-    }
-  }
 }
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.
A consulta deste caso está documentada pelo clone local e pelos SHAs. O endereço remoto não foi verificado.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/plano-gemini-Signal-Android.git" show "2dd57038758b7630c028dcfd5eaf4e27acc0b11a:core/database/src/main/java/org/signal/core/database/SqlUtil.kt"
git -C "ferramentas/plano-gemini-Signal-Android.git" show "88e33e9d302c491764852a77d1866f5cb8d7a07e:core/database/src/main/java/org/signal/core/database/SqlUtil.kt"
git -C "ferramentas/plano-gemini-Signal-Android.git" diff --no-ext-diff 2dd57038758b7630c028dcfd5eaf4e27acc0b11a 88e33e9d302c491764852a77d1866f5cb8d7a07e -- "core/database/src/main/java/org/signal/core/database/SqlUtil.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V162_ThreadUnreadSelfMentionCountFixup.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V163_RemoteMegaphoneSnoozeSupportMigration.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V186_ForeignKeyIndicesMigration.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V188_FixMessageRecipientsAndEditMessageMigration.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V203_PreKeyStaleTimestamp.kt" "app/src/main/java/org/thoughtcrime/securesms/database/helpers/migration/V265_FixFtsTriggers.kt"
```

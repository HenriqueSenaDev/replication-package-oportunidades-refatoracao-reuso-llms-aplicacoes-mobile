# Claude Opus 5.5 · Nextcloud Android · R2

Notificações de foreground de upload.

- Commit original `846e22f76c10b2b156c5f9f3145d8643b85dbc79`.
- Commit pós-refatoração `d3432835b10a2a597989d7dc67b57611c3eb0ca7`.
- Consulta local em clone local em `repositorios/nextcloud-claude-opus-5.5`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt` | modificado | [pré](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt) · [pós](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt) |
| `app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt` | modificado | [pré](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt) · [pós](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt) |
| `app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt` | modificado | [pré](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt) · [pós](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt) |
| `app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt` | modificado | [pré](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt) · [pós](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Pós · `app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt`

[pós:34](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt#L34) · [pós:36](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt#L36) · [pós:39](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt#L39)

```
   34      fun getUploadForegroundInfo(): ForegroundInfo {
   36          return getForegroundInfo(createUploadForegroundNotification(title))
   39      private fun createUploadForegroundNotification(title: String): Notification =
```

### 2. Original · `app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt`

[pré:165](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L165) · [pré:187](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L187) · [pré:191](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L191) · [pré:192](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L192) · [pré:199](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L199) · [pré:202](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L202) · [pré:211](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L211) · [pré:220](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L220)

```
  165          trySetForeground()
  187      private suspend fun trySetForeground() {
  191              val notification = createNotification(notificationTitle)
  192              updateForegroundInfo(notification)
  199      override suspend fun getForegroundInfo(): ForegroundInfo {
  202          val notification = createNotification(notificationTitle)
  211      private suspend fun updateForegroundInfo(notification: Notification) {
  220      private fun createNotification(title: String): Notification =
```

### 2. Pós · `app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt`

[pós:158](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L158) · [pós:180](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L180) · [pós:182](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L182) · [pós:189](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt#L189)

```
  158          trySetForeground()
  180      private suspend fun trySetForeground() {
  182              setForeground(notificationManager.getUploadForegroundInfo())
  189      override suspend fun getForegroundInfo(): ForegroundInfo = notificationManager.getUploadForegroundInfo()
```

### 3. Original · `app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt`

[pré:128](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L128) · [pré:149](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L149) · [pré:153](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L153) · [pré:154](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L154) · [pré:161](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L161) · [pré:164](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L164) · [pré:173](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L173) · [pré:182](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L182)

```
  128          trySetForeground()
  149      private suspend fun trySetForeground() {
  153              val notification = createNotification(notificationTitle)
  154              updateForegroundInfo(notification)
  161      override suspend fun getForegroundInfo(): ForegroundInfo {
  164          val notification = createNotification(notificationTitle)
  173      private suspend fun updateForegroundInfo(notification: Notification) {
  182      private fun createNotification(title: String): Notification =
```

### 3. Pós · `app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt`

[pós:121](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L121) · [pós:142](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L142) · [pós:144](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L144) · [pós:151](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt#L151)

```
  121          trySetForeground()
  142      private suspend fun trySetForeground() {
  144              setForeground(notificationManager.getUploadForegroundInfo())
  151      override suspend fun getForegroundInfo(): ForegroundInfo = notificationManager.getUploadForegroundInfo()
```

### 4. Original · `app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt`

[pré:135](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L135) · [pré:136](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L136) · [pré:137](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L137) · [pré:140](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L140) · [pré:146](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L146) · [pré:152](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L152) · [pré:265](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L265)

```
  135      override suspend fun getForegroundInfo(): ForegroundInfo {
  136          val notification = createNotification(context.getString(R.string.upload_files))
  137          return notificationManager.getForegroundInfo(notification)
  140      private suspend fun trySetForeground() {
  146              setForeground(notificationManager.getForegroundInfo(createNotification(title)))
  152      private fun createNotification(title: String): Notification = notificationManager.notificationBuilder
  265          trySetForeground()
```

### 4. Pós · `app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt`

[pós:135](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L135) · [pós:136](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L136) · [pós:137](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L137) · [pós:140](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L140) · [pós:146](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L146) · [pós:152](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L152) · [pós:153](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L153) · [pós:258](https://github.com/Layssaoliveira26/android/blob/d3432835b10a2a597989d7dc67b57611c3eb0ca7/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt#L258)

```
  135      override suspend fun getForegroundInfo(): ForegroundInfo {
  136          val notification = createNotification(context.getString(R.string.upload_files))
  137          return notificationManager.getForegroundInfo(notification)
  140      private suspend fun trySetForeground() {
  146              setForeground(notificationManager.getForegroundInfo(createNotification(title)))
  152      private fun createNotification(title: String): Notification =
  153          notificationManager.createSilentNotification(title, R.drawable.uploads)
  258          trySetForeground()
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt b/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt
index 9245c52..18f944a 100644
--- a/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt
+++ b/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt
@@ -8,7 +8,9 @@
 package com.nextcloud.client.jobs.upload

+import android.app.Notification
 import android.app.PendingIntent
 import android.content.Context
 import androidx.core.app.NotificationCompat
+import androidx.work.ForegroundInfo
 import com.nextcloud.client.jobs.notification.WorkerNotificationManager
 import com.nextcloud.utils.numberFormatter.NumberFormatter
@@ -27,4 +29,24 @@ class UploadNotificationManager(private val context: Context, viewThemeUtils: Vi
     ) {

+    /**
+     * Foreground info shown while an upload worker runs, titled with the current operation when one is known.
+     */
+    fun getUploadForegroundInfo(): ForegroundInfo {
+        val title = currentOperationTitle ?: context.getString(R.string.foreground_service_upload)
+        return getForegroundInfo(createUploadForegroundNotification(title))
+    }
+
+    private fun createUploadForegroundNotification(title: String): Notification =
+        NotificationCompat.Builder(context, NotificationUtils.NOTIFICATION_CHANNEL_UPLOAD)
+            .setContentTitle(title)
+            .setSmallIcon(R.drawable.uploads)
+            .setOngoing(true)
+            .setSound(null)
+            .setVibrate(null)
+            .setOnlyAlertOnce(true)
+            .setPriority(NotificationCompat.PRIORITY_LOW)
+            .setSilent(true)
+            .build()
+
     @Suppress("MagicNumber")
     fun prepareForStart(
```

### 2. `app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt b/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt
index 723f0fb..360b843 100644
--- a/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt
+++ b/app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt
@@ -187,8 +180,5 @@ class FileUploadWorker(
     private suspend fun trySetForeground() {
         try {
-            val notificationTitle = notificationManager.currentOperationTitle
-                ?: context.getString(R.string.foreground_service_upload)
-            val notification = createNotification(notificationTitle)
-            updateForegroundInfo(notification)
+            setForeground(notificationManager.getUploadForegroundInfo())
         } catch (e: Exception) {
             // Continue without foreground service - uploads will still work
@@ -197,36 +187,5 @@ class FileUploadWorker(
     }

-    override suspend fun getForegroundInfo(): ForegroundInfo {
-        val notificationTitle = notificationManager.currentOperationTitle
-            ?: context.getString(R.string.foreground_service_upload)
-        val notification = createNotification(notificationTitle)
-
-        return ForegroundServiceHelper.createWorkerForegroundInfo(
-            notificationId,
-            notification,
-            ForegroundServiceType.DataSync
-        )
-    }
-
-    private suspend fun updateForegroundInfo(notification: Notification) {
-        val foregroundInfo = ForegroundServiceHelper.createWorkerForegroundInfo(
-            notificationId,
-            notification,
-            ForegroundServiceType.DataSync
-        )
-        setForeground(foregroundInfo)
-    }
-
-    private fun createNotification(title: String): Notification =
-        NotificationCompat.Builder(context, NotificationUtils.NOTIFICATION_CHANNEL_UPLOAD)
-            .setContentTitle(title)
-            .setSmallIcon(R.drawable.uploads)
-            .setOngoing(true)
-            .setSound(null)
-            .setVibrate(null)
-            .setOnlyAlertOnce(true)
-            .setPriority(NotificationCompat.PRIORITY_LOW)
-            .setSilent(true)
-            .build()
+    override suspend fun getForegroundInfo(): ForegroundInfo = notificationManager.getUploadForegroundInfo()

     private enum class UploadFilesResult {
```

### 3. `app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt b/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt
index 472071e..a318c3c 100644
--- a/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt
+++ b/app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt
@@ -149,8 +142,5 @@ class AlbumFileUploadWorker(
     private suspend fun trySetForeground() {
         try {
-            val notificationTitle = notificationManager.currentOperationTitle
-                ?: context.getString(R.string.foreground_service_upload)
-            val notification = createNotification(notificationTitle)
-            updateForegroundInfo(notification)
+            setForeground(notificationManager.getUploadForegroundInfo())
         } catch (e: Exception) {
             // Continue without foreground service - uploads will still work
@@ -159,36 +149,5 @@ class AlbumFileUploadWorker(
     }

-    override suspend fun getForegroundInfo(): ForegroundInfo {
-        val notificationTitle = notificationManager.currentOperationTitle
-            ?: context.getString(R.string.foreground_service_upload)
-        val notification = createNotification(notificationTitle)
-
-        return ForegroundServiceHelper.createWorkerForegroundInfo(
-            notificationId,
-            notification,
-            ForegroundServiceType.DataSync
-        )
-    }
-
-    private suspend fun updateForegroundInfo(notification: Notification) {
-        val foregroundInfo = ForegroundServiceHelper.createWorkerForegroundInfo(
-            notificationId,
-            notification,
-            ForegroundServiceType.DataSync
-        )
-        setForeground(foregroundInfo)
-    }
-
-    private fun createNotification(title: String): Notification =
-        NotificationCompat.Builder(context, NotificationUtils.NOTIFICATION_CHANNEL_UPLOAD)
-            .setContentTitle(title)
-            .setSmallIcon(R.drawable.uploads)
-            .setOngoing(true)
-            .setSound(null)
-            .setVibrate(null)
-            .setOnlyAlertOnce(true)
-            .setPriority(NotificationCompat.PRIORITY_LOW)
-            .setSilent(true)
-            .build()
+    override suspend fun getForegroundInfo(): ForegroundInfo = notificationManager.getUploadForegroundInfo()

     @Suppress("LongMethod", "DEPRECATION")
```

### 4. `app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt b/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt
index 309b1cd..74241cd 100644
--- a/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt
+++ b/app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt
@@ -150,13 +150,6 @@ class AutoUploadWorker(
     }

-    private fun createNotification(title: String): Notification = notificationManager.notificationBuilder
-        .setContentTitle(title)
-        .setSmallIcon(R.drawable.uploads)
-        .setOngoing(true)
-        .setSound(null)
-        .setVibrate(null)
-        .setOnlyAlertOnce(true)
-        .setSilent(true)
-        .build()
+    private fun createNotification(title: String): Notification =
+        notificationManager.createSilentNotification(title, R.drawable.uploads)

     private fun getStartNotificationTitle(): Pair<String, String>? = try {
```

## Limites de consulta

- Localizador de símbolos sem ocorrência em `app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt` na revisão [pré](https://github.com/Layssaoliveira26/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt). O arquivo integral está disponível no objeto Git.

## Consulta integral

Execute na raiz do pacote, no ambiente onde o clone estiver disponível. Caso o clone esteja em outro local, ajuste o caminho passado a git -C. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "repositorios/nextcloud-claude-opus-5.5" show "846e22f76c10b2b156c5f9f3145d8643b85dbc79:app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt"
git -C "repositorios/nextcloud-claude-opus-5.5" show "d3432835b10a2a597989d7dc67b57611c3eb0ca7:app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt"
git -C "repositorios/nextcloud-claude-opus-5.5" diff --no-ext-diff 846e22f76c10b2b156c5f9f3145d8643b85dbc79 d3432835b10a2a597989d7dc67b57611c3eb0ca7 -- "app/src/main/java/com/nextcloud/client/jobs/upload/UploadNotificationManager.kt" "app/src/main/java/com/nextcloud/client/jobs/upload/FileUploadWorker.kt" "app/src/main/java/com/nextcloud/client/jobs/upload/AlbumFileUploadWorker.kt" "app/src/main/java/com/nextcloud/client/jobs/autoUpload/AutoUploadWorker.kt"
```

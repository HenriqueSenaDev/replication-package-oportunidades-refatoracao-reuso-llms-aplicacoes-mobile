# Gemini 4 Neon High · Nextcloud Android · R4

Polling de tarefas e de mensagens.

- Commit original `846e22f76c10b2b156c5f9f3145d8643b85dbc79`.
- Commit pós-refatoração `de76641cfa96ac78f624f62b892531b2879ff00f`.
- Consulta local em `ferramentas/plano-gemini-android.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt` | adicionado | [pós](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt) |
| `app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt) · [pós](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt) |
| `app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt) · [pós](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Pós · `app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt`

[pós:17](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt#L17) · [pós:22](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt#L22) · [pós:26](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt#L26) · [pós:39](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt#L39) · [pós:40](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt#L40)

```
   17  class CoroutinePoller(
   22      private var pollingJob: Job? = null
   26          pollingJob = scope.launch(dispatcher) {
   39          pollingJob?.cancel()
   40          pollingJob = null
```

### 2. Original · `app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt`

[pré:74](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L74) · [pré:82](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L82) · [pré:83](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L83) · [pré:85](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L85) · [pré:101](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L101) · [pré:102](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L102) · [pré:103](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L103) · [pré:168](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L168) · [pré:184](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L184) · [pré:201](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L201)

```
   74      private var pollingJob: Job? = null
   82      fun startPolling(sessionId: Long?) {
   83          stopPolling()
   85          pollingJob = viewModelScope.launch(Dispatchers.IO) {
  101      fun stopPolling() {
  102          pollingJob?.cancel()
  103          pollingJob = null
  168          fetchTaskList()
  184              fetchTaskList()
  201      fun fetchTaskList() = viewModelScope.launch(Dispatchers.IO) {
```

### 2. Pós · `app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt`

[pós:73](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L73) · [pós:81](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L81) · [pós:82](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L82) · [pós:88](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L88) · [pós:93](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L93) · [pós:94](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L94) · [pós:98](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L98) · [pós:164](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L164) · [pós:197](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L197) · [pós:198](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt#L198) · 10 de 13 linhas localizadas no recorte.

```
   73      private val poller = CoroutinePoller(viewModelScope, POLLING_INTERVAL_MS)
   81      fun startPolling(sessionId: Long?) {
   82          poller.start(
   88                  refreshTaskList(showErrorOnFailure = false)
   93      fun stopPolling() {
   94          poller.stop()
   98      private suspend fun refreshTaskList(showErrorOnFailure: Boolean) {
  164          fetchTaskList()
  197      fun fetchTaskList() = viewModelScope.launch(Dispatchers.IO) {
  198          refreshTaskList(showErrorOnFailure = true)
```

### 3. Original · `app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt`

[pré:46](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L46) · [pré:67](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L67) · [pré:82](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L82) · [pré:83](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L83) · [pré:86](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L86) · [pré:94](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L94) · [pré:95](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L95) · [pré:96](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L96) · [pré:160](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L160) · [pré:213](https://github.com/Emilly-Pinheiro/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L213) · 10 de 15 linhas localizadas no recorte.

```
   46      private var pollingJob: Job? = null
   67                  currentChatTaskId != null -> startPolling(sessionId)
   82      fun startPolling(sessionId: Long) {
   83          stopPolling()
   86          pollingJob = viewModelScope.launch(Dispatchers.IO) {
   94      fun stopPolling() {
   95          pollingJob?.cancel()
   96          pollingJob = null
  160              startPolling(sessionId)
  213      override fun onCleared() {
```

### 3. Pós · `app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt`

[pós:44](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L44) · [pós:65](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L65) · [pós:80](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L80) · [pós:81](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L81) · [pós:84](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L84) · [pós:89](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L89) · [pós:90](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L90) · [pós:115](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L115) · [pós:154](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L154) · [pós:207](https://github.com/Emilly-Pinheiro/android/blob/de76641cfa96ac78f624f62b892531b2879ff00f/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt#L207) · 10 de 14 linhas localizadas no recorte.

```
   44      private val poller = CoroutinePoller(viewModelScope, POLLING_INTERVAL_MS)
   65                  currentChatTaskId != null -> startPolling(sessionId)
   80      fun startPolling(sessionId: Long) {
   81          stopPolling()
   84          poller.start {
   89      fun stopPolling() {
   90          poller.stop()
  115          stopPolling()
  154              startPolling(sessionId)
  207      override fun onCleared() {
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt b/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt
new file mode 100644
index 0000000..849462a
--- /dev/null
+++ b/app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt
@@ -0,0 +1,42 @@
+/*
+ * Nextcloud - Android Client
+ *
+ * SPDX-FileCopyrightText: 2026 Nextcloud GmbH and Nextcloud contributors
+ * SPDX-License-Identifier: AGPL-3.0-or-later
+ */
+package com.nextcloud.client.utils
+
+import kotlinx.coroutines.CoroutineDispatcher
+import kotlinx.coroutines.CoroutineScope
+import kotlinx.coroutines.Dispatchers
+import kotlinx.coroutines.Job
+import kotlinx.coroutines.delay
+import kotlinx.coroutines.isActive
+import kotlinx.coroutines.launch
+
+class CoroutinePoller(
+    private val scope: CoroutineScope,
+    private val intervalMs: Long,
+    private val dispatcher: CoroutineDispatcher = Dispatchers.IO
+) {
+    private var pollingJob: Job? = null
+
+    fun start(onStopped: (() -> Unit)? = null, poll: suspend () -> Unit) {
+        stop()
+        pollingJob = scope.launch(dispatcher) {
+            try {
+                while (isActive) {
+                    delay(intervalMs)
+                    poll()
+                }
+            } finally {
+                onStopped?.invoke()
+            }
+        }
+    }
+
+    fun stop() {
+        pollingJob?.cancel()
+        pollingJob = null
+    }
+}
```

### 2. `app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt b/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt
index 0a683f5..80f3883 100644
--- a/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt
+++ b/app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt
@@ -14,4 +14,5 @@ import com.nextcloud.client.assistant.model.ScreenOverlayState
 import com.nextcloud.client.assistant.repository.local.AssistantLocalRepository
 import com.nextcloud.client.assistant.repository.remote.AssistantRemoteRepository
+import com.nextcloud.client.utils.CoroutinePoller
 import com.nextcloud.utils.AppConstants.MILLIS_PER_SECOND
 import com.owncloud.android.R
@@ -72,5 +71,5 @@ class AssistantViewModel(
     val filteredTaskList: StateFlow<List<Task>?> = _filteredTaskList

-    private var pollingJob: Job? = null
+    private val poller = CoroutinePoller(viewModelScope, POLLING_INTERVAL_MS)

     init {
@@ -81,18 +80,11 @@ class AssistantViewModel(
     // region task polling
     fun startPolling(sessionId: Long?) {
-        stopPolling()
-
-        pollingJob = viewModelScope.launch(Dispatchers.IO) {
-            try {
-                while (isActive) {
-                    delay(POLLING_INTERVAL_MS)
-                    val taskType = _selectedTaskType.value ?: continue
-                    if (!taskType.isChat()) {
-                        Log_OC.d(TAG, "Polling task list")
-                        pollTaskList()
-                    }
-                }
-            } finally {
-                Log_OC.d(TAG, "Polling cancelled, sessionId: $sessionId")
+        poller.start(
+            onStopped = { Log_OC.d(TAG, "Polling cancelled, sessionId: $sessionId") }
+        ) {
+            val taskType = _selectedTaskType.value ?: return@start
+            if (!taskType.isChat()) {
+                Log_OC.d(TAG, "Polling task list")
+                refreshTaskList(showErrorOnFailure = false)
             }
         }
@@ -100,22 +92,26 @@ class AssistantViewModel(

     fun stopPolling() {
-        pollingJob?.cancel()
-        pollingJob = null
+        poller.stop()
     }
     // endregion

-    private suspend fun pollTaskList() {
-        val taskType = _selectedTaskType.value?.id ?: return
+    private suspend fun refreshTaskList(showErrorOnFailure: Boolean) {
+        val taskTypeId = _selectedTaskType.value?.id ?: return

-        val cachedTasks = localRepository.getCachedTasks(accountName, taskType)
+        val cachedTasks = localRepository.getCachedTasks(accountName, taskTypeId)
         if (cachedTasks.isNotEmpty()) {
             _filteredTaskList.value = cachedTasks.sortedByDescending { it.id }
         }

-        val result = remoteRepository.getTaskList(taskType)
+        val result = remoteRepository.getTaskList(taskTypeId)
         if (result != null) {
             taskList = result
-            _filteredTaskList.value = taskList?.sortedByDescending { it.id }
+            _filteredTaskList.value = result.sortedByDescending { it.id }
             localRepository.cacheTasks(result, accountName)
+            if (showErrorOnFailure) {
+                updateSnackbarMessage(null)
+            }
+        } else if (showErrorOnFailure) {
+            updateSnackbarMessage(R.string.assistant_screen_task_list_error_state_message)
         }
     }
@@ -200,19 +196,5 @@ class AssistantViewModel(

     fun fetchTaskList() = viewModelScope.launch(Dispatchers.IO) {
-        val taskTypeId = _selectedTaskType.value?.id ?: return@launch
-
-        val cached = localRepository.getCachedTasks(accountName, taskTypeId)
-        if (cached.isNotEmpty()) {
-            _filteredTaskList.update {
-                cached.sortedByDescending { it.id }
-            }
-        }
-
-        remoteRepository.getTaskList(taskTypeId)?.let { result ->
-            taskList = result
-            _filteredTaskList.value = result.sortedByDescending { it.id }
-            localRepository.cacheTasks(result, accountName)
-            updateSnackbarMessage(null)
-        } ?: updateSnackbarMessage(R.string.assistant_screen_task_list_error_state_message)
+        refreshTaskList(showErrorOnFailure = true)
     }

@@ -290,3 +272,7 @@ class AssistantViewModel(
         }
     }
+
+    override fun onCleared() {
+        stopPolling()
+    }
 }
```

### 3. `app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt`

```diff
diff --git a/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt b/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt
index 415775d..82caa0b 100644
--- a/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt
+++ b/app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt
@@ -12,4 +12,5 @@ import androidx.lifecycle.viewModelScope
 import com.nextcloud.client.assistant.model.GenerationCheckResult
 import com.nextcloud.client.assistant.repository.remote.AssistantRemoteRepository
+import com.nextcloud.client.utils.CoroutinePoller
 import com.nextcloud.utils.AppConstants.MILLIS_PER_SECOND
 import com.nextcloud.utils.date.DateFormatPattern
@@ -44,5 +42,5 @@ class ChatViewModel(private val remoteRepository: AssistantRemoteRepository) : V
     private var currentMessages: List<ChatMessage> = emptyList()
     private var currentChatTaskId: String? = null
-    private var pollingJob: Job? = null
+    private val poller = CoroutinePoller(viewModelScope, POLLING_INTERVAL_MS)

     fun selectConversation(sessionId: Long) {
@@ -84,15 +82,11 @@ class ChatViewModel(private val remoteRepository: AssistantRemoteRepository) : V
         _uiState.update { ChatUIState.Thinking(currentMessages) }

-        pollingJob = viewModelScope.launch(Dispatchers.IO) {
-            while (isActive) {
-                delay(POLLING_INTERVAL_MS)
-                fetchNewChatMessage(sessionId)
-            }
+        poller.start {
+            fetchNewChatMessage(sessionId)
         }
     }

     fun stopPolling() {
-        pollingJob?.cancel()
-        pollingJob = null
+        poller.stop()
     }

```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/plano-gemini-android.git" show "846e22f76c10b2b156c5f9f3145d8643b85dbc79:app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt"
git -C "ferramentas/plano-gemini-android.git" show "de76641cfa96ac78f624f62b892531b2879ff00f:app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt"
git -C "ferramentas/plano-gemini-android.git" diff --no-ext-diff 846e22f76c10b2b156c5f9f3145d8643b85dbc79 de76641cfa96ac78f624f62b892531b2879ff00f -- "app/src/main/java/com/nextcloud/client/utils/CoroutinePoller.kt" "app/src/main/java/com/nextcloud/client/assistant/AssistantViewModel.kt" "app/src/main/java/com/nextcloud/client/assistant/chat/ChatViewModel.kt"
```

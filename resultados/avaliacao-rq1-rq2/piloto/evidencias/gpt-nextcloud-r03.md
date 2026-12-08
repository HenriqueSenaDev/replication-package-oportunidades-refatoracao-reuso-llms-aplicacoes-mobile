# GPT-6.1 Sol Extra High · Nextcloud Android · R3

Tematização de botões de diálogos.

- Commit original `846e22f76c10b2b156c5f9f3145d8643b85dbc79`.
- Commit pós-refatoração `289da3da2c34a1f9dd1f0e974401ca11777c774f`.
- Consulta local em `ferramentas/rq3-nextcloud-gpt-objetos.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt) · [pós](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt) |
| `app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt) · [pós](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt) |
| `app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt) · [pós](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt) |
| `app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt) · [pós](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt`

[pré:15](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L15) · [pré:20](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L20) · [pré:23](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L23) · [pré:26](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L26)

```
   15  fun Dialog?.themeButtons(util: ViewThemeUtils?) {
   20          (getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton)?.let {
   23          (getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton)?.let {
   26          (getButton(AlertDialog.BUTTON_NEUTRAL) as? MaterialButton)?.let {
```

### 1. Pós · `app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt`

[pós:17](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L17) · [pós:25](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L25) · [pós:28](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L28) · [pós:31](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt#L31)

```
   17  fun Dialog?.themeButtons(util: ViewThemeUtils?) {
   25      (getButton(DialogInterface.BUTTON_POSITIVE) as? MaterialButton)?.let {
   28      (getButton(DialogInterface.BUTTON_NEGATIVE) as? MaterialButton)?.let {
   31      (getButton(DialogInterface.BUTTON_NEUTRAL) as? MaterialButton)?.let {
```

### 2. Original · `app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt`

[pré:62](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L62) · [pré:63](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L63) · [pré:64](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L64) · [pré:67](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L67) · [pré:71](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L71) · [pré:77](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L77) · [pré:86](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L86) · [pré:128](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L128) · [pré:149](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L149)

```
   62      override fun onStart() {
   63          super.onStart()
   64          bindButton()
   67      private fun bindButton() {
   71              positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
   77              val negativeButton = dialog.getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton
   86          bindButton()
  128                  bindButton()
  149          if (which != AlertDialog.BUTTON_POSITIVE) {
```

### 2. Pós · `app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt`

[pós:62](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L62) · [pós:63](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L63) · [pós:64](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L64) · [pós:67](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L67) · [pós:71](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L71) · [pós:73](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L73) · [pós:79](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L79) · [pós:116](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L116) · [pós:137](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt#L137)

```
   62      override fun onStart() {
   63          super.onStart()
   64          bindButton()
   67      private fun bindButton() {
   71              positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
   73              dialog.themeButtons(viewThemeUtils)
   79          bindButton()
  116                  bindButton()
  137          if (which != AlertDialog.BUTTON_POSITIVE) {
```

### 3. Original · `app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt`

[pré:81](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L81) · [pré:82](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L82) · [pré:83](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L83) · [pré:86](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L86) · [pré:90](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L90) · [pré:96](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L96) · [pré:105](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L105) · [pré:159](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L159) · [pré:180](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L180)

```
   81      override fun onStart() {
   82          super.onStart()
   83          bindButton()
   86      private fun bindButton() {
   90              positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
   96              val negativeButton = dialog.getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton
  105          bindButton()
  159                  bindButton()
  180          if (which == AlertDialog.BUTTON_POSITIVE) {
```

### 3. Pós · `app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt`

[pós:81](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L81) · [pós:82](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L82) · [pós:83](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L83) · [pós:86](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L86) · [pós:90](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L90) · [pós:92](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L92) · [pós:98](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L98) · [pós:143](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L143) · [pós:164](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt#L164)

```
   81      override fun onStart() {
   82          super.onStart()
   83          bindButton()
   86      private fun bindButton() {
   90              positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
   92              dialog.themeButtons(viewThemeUtils)
   98          bindButton()
  143                  bindButton()
  164          if (which == AlertDialog.BUTTON_POSITIVE) {
```

### 4. Original · `app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt`

[pré:49](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L49) · [pré:50](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L50) · [pré:57](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L57) · [pré:61](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L61) · [pré:65](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L65) · [pré:98](https://github.com/HenriqueSenaDev/android/blob/846e22f76c10b2b156c5f9f3145d8643b85dbc79/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L98)

```
   49      override fun onStart() {
   50          super.onStart()
   57              val positiveButton = dialog.getButton(DatePickerDialog.BUTTON_POSITIVE) as MaterialButton?
   61              val negativeButton = dialog.getButton(DatePickerDialog.BUTTON_NEGATIVE) as MaterialButton?
   65              val neutralButton = dialog.getButton(DatePickerDialog.BUTTON_NEUTRAL) as MaterialButton?
   98                  Dialog.BUTTON_NEGATIVE,
```

### 4. Pós · `app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt`

[pós:49](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L49) · [pós:50](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L50) · [pós:52](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L52) · [pós:81](https://github.com/HenriqueSenaDev/android/blob/289da3da2c34a1f9dd1f0e974401ca11777c774f/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt#L81)

```
   49      override fun onStart() {
   50          super.onStart()
   52          dialog.themeButtons(viewThemeUtils)
   81                  Dialog.BUTTON_NEGATIVE,
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt`

```diff
diff --git a/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt b/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt
index fd159e8..fb69ea5 100644
--- a/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt
+++ b/app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt
@@ -9,4 +9,6 @@ package com.owncloud.android.ui.dialog.extensions

 import android.app.Dialog
+import android.content.DialogInterface
+import android.widget.Button
 import androidx.appcompat.app.AlertDialog
 import com.google.android.material.button.MaterialButton
@@ -14,17 +16,19 @@ import com.owncloud.android.utils.theme.ViewThemeUtils

 fun Dialog?.themeButtons(util: ViewThemeUtils?) {
-    val alertDialog = this as? AlertDialog ?: return
     val material = util?.material ?: return
+    val getButton: (Int) -> Button? = when (this) {
+        is AlertDialog -> this::getButton
+        is android.app.AlertDialog -> this::getButton
+        else -> return
+    }

-    with(alertDialog) {
-        (getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton)?.let {
-            material.colorMaterialButtonPrimaryTonal(it)
-        }
-        (getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton)?.let {
-            material.colorMaterialButtonPrimaryBorderless(it)
-        }
-        (getButton(AlertDialog.BUTTON_NEUTRAL) as? MaterialButton)?.let {
-            material.colorMaterialButtonPrimaryBorderless(it)
-        }
+    (getButton(DialogInterface.BUTTON_POSITIVE) as? MaterialButton)?.let {
+        material.colorMaterialButtonPrimaryTonal(it)
+    }
+    (getButton(DialogInterface.BUTTON_NEGATIVE) as? MaterialButton)?.let {
+        material.colorMaterialButtonPrimaryBorderless(it)
+    }
+    (getButton(DialogInterface.BUTTON_NEUTRAL) as? MaterialButton)?.let {
+        material.colorMaterialButtonPrimaryBorderless(it)
     }
 }
```

### 2. `app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt`

```diff
diff --git a/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt b/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt
index 4084f99..9341ac5 100644
--- a/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt
+++ b/app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt
@@ -30,4 +29,5 @@ import com.owncloud.android.databinding.CreateAlbumDialogBinding
 import com.owncloud.android.datamodel.FileDataStorageManager
 import com.owncloud.android.ui.activity.ComponentsGetter
+import com.owncloud.android.ui.dialog.extensions.themeButtons
 import com.owncloud.android.utils.KeyboardUtils
 import com.owncloud.android.utils.theme.ViewThemeUtils
@@ -70,13 +70,6 @@ class CreateAlbumDialogFragment :
         if (dialog is AlertDialog) {
             positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
-            positiveButton?.let {
-                it.isEnabled = false
-                viewThemeUtils.material.colorMaterialButtonPrimaryTonal(it)
-            }
-
-            val negativeButton = dialog.getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton
-            negativeButton?.let {
-                viewThemeUtils.material.colorMaterialButtonPrimaryBorderless(it)
-            }
+            positiveButton?.isEnabled = false
+            dialog.themeButtons(viewThemeUtils)
         }
     }
```

### 3. `app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt`

```diff
diff --git a/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt b/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt
index 773b969..ba4a256 100644
--- a/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt
+++ b/app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt
@@ -40,4 +39,5 @@ import com.owncloud.android.lib.resources.status.OCCapability
 import com.owncloud.android.ui.activity.ComponentsGetter
 import com.owncloud.android.ui.activity.FileDisplayActivity
+import com.owncloud.android.ui.dialog.extensions.themeButtons
 import com.owncloud.android.utils.KeyboardUtils
 import com.owncloud.android.utils.theme.ViewThemeUtils
@@ -89,13 +89,6 @@ class CreateFolderDialogFragment :
         if (dialog is AlertDialog) {
             positiveButton = dialog.getButton(AlertDialog.BUTTON_POSITIVE) as? MaterialButton
-            positiveButton?.let {
-                it.isEnabled = false
-                viewThemeUtils.material.colorMaterialButtonPrimaryTonal(it)
-            }
-
-            val negativeButton = dialog.getButton(AlertDialog.BUTTON_NEGATIVE) as? MaterialButton
-            negativeButton?.let {
-                viewThemeUtils.material.colorMaterialButtonPrimaryBorderless(it)
-            }
+            positiveButton?.isEnabled = false
+            dialog.themeButtons(viewThemeUtils)
         }
     }
```

### 4. `app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt`

```diff
diff --git a/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt b/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt
index d83c4b0..c2de190 100644
--- a/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt
+++ b/app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt
@@ -21,7 +21,7 @@ import android.text.format.DateUtils
 import android.widget.DatePicker
 import androidx.fragment.app.DialogFragment
-import com.google.android.material.button.MaterialButton
 import com.nextcloud.client.di.Injectable
 import com.owncloud.android.R
+import com.owncloud.android.ui.dialog.extensions.themeButtons
 import com.owncloud.android.utils.theme.ViewThemeUtils
 import java.util.Calendar
@@ -50,22 +50,5 @@ class ExpirationDatePickerDialogFragment :
         super.onStart()

-        val currentDialog = dialog
-
-        if (currentDialog != null) {
-            val dialog = currentDialog as DatePickerDialog
-
-            val positiveButton = dialog.getButton(DatePickerDialog.BUTTON_POSITIVE) as MaterialButton?
-            if (positiveButton != null) {
-                viewThemeUtils?.material?.colorMaterialButtonPrimaryTonal(positiveButton)
-            }
-            val negativeButton = dialog.getButton(DatePickerDialog.BUTTON_NEGATIVE) as MaterialButton?
-            if (negativeButton != null) {
-                viewThemeUtils?.material?.colorMaterialButtonPrimaryBorderless(negativeButton)
-            }
-            val neutralButton = dialog.getButton(DatePickerDialog.BUTTON_NEUTRAL) as MaterialButton?
-            if (neutralButton != null) {
-                viewThemeUtils?.material?.colorMaterialButtonPrimaryBorderless(neutralButton)
-            }
-        }
+        dialog.themeButtons(viewThemeUtils)
     }

```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-nextcloud-gpt-objetos.git" show "846e22f76c10b2b156c5f9f3145d8643b85dbc79:app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt"
git -C "ferramentas/rq3-nextcloud-gpt-objetos.git" show "289da3da2c34a1f9dd1f0e974401ca11777c774f:app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt"
git -C "ferramentas/rq3-nextcloud-gpt-objetos.git" diff --no-ext-diff 846e22f76c10b2b156c5f9f3145d8643b85dbc79 289da3da2c34a1f9dd1f0e974401ca11777c774f -- "app/src/main/java/com/owncloud/android/ui/dialog/extensions/DialogExtensions.kt" "app/src/main/java/com/owncloud/android/ui/dialog/CreateAlbumDialogFragment.kt" "app/src/main/java/com/owncloud/android/ui/dialog/CreateFolderDialogFragment.kt" "app/src/main/java/com/owncloud/android/ui/dialog/ExpirationDatePickerDialogFragment.kt"
```

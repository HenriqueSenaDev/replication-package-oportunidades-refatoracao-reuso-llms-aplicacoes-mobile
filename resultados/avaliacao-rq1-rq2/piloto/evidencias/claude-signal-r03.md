# Claude Opus 5.5 · Signal Android · R3

Endereços e intents da Play Store.

- Commit original `2dd57038758b7630c028dcfd5eaf4e27acc0b11a`.
- Commit pós-refatoração `2404e3769584de985a6e17e17c6ad8529daf9e2d`.
- Consulta local em clone local em `repositorios/Signal-Android-claude-opus-5.5`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt` | modificado | [pré](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt) · [pós](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt) |
| `app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java` | modificado | [pré](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java) · [pós](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java) |
| `app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt` | modificado | [pré](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt) · [pós](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt) |
| `app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt` | modificado | [pré](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt) · [pós](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt) |
| `feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt` | modificado | [pré](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt) · [pós](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt`

[pré:19](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L19) · [pré:23](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L23) · [pré:25](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L25)

```
   19    const val PLAY_STORE_PACKAGE = "com.android.vending"
   23    fun openPlayStoreSettings(context: Context) {
   25        context.startActivity(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", PLAY_STORE_PACKAGE, null)))
```

### 1. Pós · `core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt`

[pós:19](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L19) · [pós:22](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L22) · [pós:25](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L25) · [pós:29](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L29) · [pós:30](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L30) · [pós:35](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L35) · [pós:37](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt#L37)

```
   19    const val PLAY_STORE_PACKAGE = "com.android.vending"
   22    const val APK_DOWNLOAD_URL = "https://signal.org/android/apk"
   25    const val PLAY_STORE_WEB_URL = "https://play.google.com/store/apps/"
   29    fun createStoreListingIntent(packageName: String): Intent {
   30      return Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=$packageName"))
   35    fun openPlayStoreSettings(context: Context) {
   37        context.startActivity(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", PLAY_STORE_PACKAGE, null)))
```

### 2. Original · `app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java`

[pré:16](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L16) · [pré:18](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L18) · [pré:20](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L20) · [pré:24](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L24) · [pré:26](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L26) · [pré:30](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L30) · [pré:34](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L34) · [pré:38](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L38) · [pré:40](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L40)

```
   16    public static void openPlayStoreOrOurApkDownloadPage(@NonNull Context context) {
   18        CommunicationActions.openBrowserLink(context, "https://signal.org/android/apk");
   20        openPlayStore(context);
   24    public static void openPlayStoreHome(@NonNull Context context) {
   26        Intent intent = new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=com.android.vending"));
   30        CommunicationActions.openBrowserLink(context, "https://play.google.com/store/apps/");
   34    private static void openPlayStore(@NonNull Context context) {
   38        context.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + packageName)));
   40        CommunicationActions.openBrowserLink(context, "https://play.google.com/store/apps/details?id=" + packageName);
```

### 2. Pós · `app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java`

[pós:15](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L15) · [pós:17](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L17) · [pós:19](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L19) · [pós:23](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L23) · [pós:25](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L25) · [pós:26](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L26) · [pós:29](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L29) · [pós:33](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L33) · [pós:37](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L37) · [pós:39](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java#L39)

```
   15    public static void openPlayStoreOrOurApkDownloadPage(@NonNull Context context) {
   17        CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.APK_DOWNLOAD_URL);
   19        openPlayStore(context);
   23    public static void openPlayStoreHome(@NonNull Context context) {
   25        Intent intent = org.signal.core.util.PlayStoreUtil.createStoreListingIntent(org.signal.core.util.PlayStoreUtil.PLAY_STORE_PACKAGE);
   26        intent.setPackage(org.signal.core.util.PlayStoreUtil.PLAY_STORE_PACKAGE);
   29        CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.PLAY_STORE_WEB_URL);
   33    private static void openPlayStore(@NonNull Context context) {
   37        context.startActivity(org.signal.core.util.PlayStoreUtil.createStoreListingIntent(packageName));
   39        CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.PLAY_STORE_WEB_URL + "details?id=" + packageName);
```

### 3. Original · `app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt`

[pré:54](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt#L54) · [pré:58](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt#L58)

```
   54          intent = Intent(Intent.ACTION_VIEW, Uri.parse("https://signal.org/android/apk"))
   58          intent = Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=$packageName"))
```

### 3. Pós · `app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt`

[pós:55](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt#L55) · [pós:58](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt#L58)

```
   55          intent = Intent(Intent.ACTION_VIEW, Uri.parse(PlayStoreUtil.APK_DOWNLOAD_URL))
   58          intent = PlayStoreUtil.createStoreListingIntent(context.packageName)
```

### 4. Original · `app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt`

[pré:39](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt#L39) · [pré:71](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt#L71)

```
   39      private const val APK_DOWNLOAD_URL = "https://signal.org/android/apk"
   71          _actions.send(AppearanceSettingsAction.OpenBrowserLink(APK_DOWNLOAD_URL))
```

### 4. Pós · `app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt`

[pós:71](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt#L71)

```
   71          _actions.send(AppearanceSettingsAction.OpenBrowserLink(PlayStoreUtil.APK_DOWNLOAD_URL))
```

### 5. Original · `feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt`

[pré:758](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L758) · [pré:1448](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1448) · [pré:1449](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1449) · [pré:1459](https://github.com/Layssaoliveira26/Signal-Android/blob/2dd57038758b7630c028dcfd5eaf4e27acc0b11a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1459)

```
  758          SignalLoginPaymentScreenActions.OpenPlayStore -> openPlayStore(context)
 1448  private fun openPlayStore(context: Context) {
 1449    val intent = Intent(Intent.ACTION_VIEW, "market://details?id=com.android.vending".toUri()).apply {
 1459      openUrl(context, "https://play.google.com/store/apps/")
```

### 5. Pós · `feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt`

[pós:759](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L759) · [pós:1449](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1449) · [pós:1450](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1450) · [pós:1451](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1451) · [pós:1460](https://github.com/Layssaoliveira26/Signal-Android/blob/2404e3769584de985a6e17e17c6ad8529daf9e2d/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt#L1460)

```
  759          SignalLoginPaymentScreenActions.OpenPlayStore -> openPlayStore(context)
 1449  private fun openPlayStore(context: Context) {
 1450    val intent = PlayStoreUtil.createStoreListingIntent(PlayStoreUtil.PLAY_STORE_PACKAGE).apply {
 1451      setPackage(PlayStoreUtil.PLAY_STORE_PACKAGE)
 1460      openUrl(context, PlayStoreUtil.PLAY_STORE_WEB_URL)
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt`

```diff
diff --git a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt b/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt
index f423ad6..589d9f2 100644
--- a/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt
+++ b/core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt
@@ -19,4 +19,16 @@ object PlayStoreUtil {
   const val PLAY_STORE_PACKAGE = "com.android.vending"

+  /** Download page for builds that manage their own updates instead of using the Play Store. */
+  const val APK_DOWNLOAD_URL = "https://signal.org/android/apk"
+
+  /** Web version of the Play Store, used when the store app cannot be opened. */
+  const val PLAY_STORE_WEB_URL = "https://play.google.com/store/apps/"
+
+  /** Creates an [Intent] that opens the store listing of [packageName] in the installed app store. */
+  @JvmStatic
+  fun createStoreListingIntent(packageName: String): Intent {
+    return Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=$packageName"))
+  }
+
   /** Opens the system app info screen for the Play Store, where the user can enable it. */
   @JvmStatic
```

### 2. `app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java b/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java
index 998cecd..af88e36 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java
+++ b/app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java
@@ -16,5 +15,5 @@ public final class PlayStoreUtil {
   public static void openPlayStoreOrOurApkDownloadPage(@NonNull Context context) {
     if (BuildConfig.MANAGES_APP_UPDATES) {
-      CommunicationActions.openBrowserLink(context, "https://signal.org/android/apk");
+      CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.APK_DOWNLOAD_URL);
     } else {
       openPlayStore(context);
@@ -24,9 +23,9 @@ public final class PlayStoreUtil {
   public static void openPlayStoreHome(@NonNull Context context) {
     try {
-      Intent intent = new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=com.android.vending"));
-      intent.setPackage("com.android.vending");
+      Intent intent = org.signal.core.util.PlayStoreUtil.createStoreListingIntent(org.signal.core.util.PlayStoreUtil.PLAY_STORE_PACKAGE);
+      intent.setPackage(org.signal.core.util.PlayStoreUtil.PLAY_STORE_PACKAGE);
       context.startActivity(intent);
     } catch (android.content.ActivityNotFoundException e) {
-      CommunicationActions.openBrowserLink(context, "https://play.google.com/store/apps/");
+      CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.PLAY_STORE_WEB_URL);
     }
   }
@@ -36,7 +35,7 @@ public final class PlayStoreUtil {

     try {
-      context.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + packageName)));
+      context.startActivity(org.signal.core.util.PlayStoreUtil.createStoreListingIntent(packageName));
     } catch (ActivityNotFoundException e) {
-      CommunicationActions.openBrowserLink(context, "https://play.google.com/store/apps/details?id=" + packageName);
+      CommunicationActions.openBrowserLink(context, org.signal.core.util.PlayStoreUtil.PLAY_STORE_WEB_URL + "details?id=" + packageName);
     }
   }
```

### 3. `app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt b/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt
index 1df3418..c8db327 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt
@@ -52,9 +53,8 @@ class DeprecatedNotificationJob private constructor(parameters: Parameters) : Jo
       if (BuildConfig.MANAGES_APP_UPDATES) {
         Log.d(TAG, "Showing deprecated notification for website APK")
-        intent = Intent(Intent.ACTION_VIEW, Uri.parse("https://signal.org/android/apk"))
+        intent = Intent(Intent.ACTION_VIEW, Uri.parse(PlayStoreUtil.APK_DOWNLOAD_URL))
       } else {
         Log.d(TAG, "Showing deprecated notification for PlayStore")
-        val packageName = context.packageName
-        intent = Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=$packageName"))
+        intent = PlayStoreUtil.createStoreListingIntent(context.packageName)
       }

```

### 4. `app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt`

```diff
diff --git a/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt b/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt
index 75bea17..2ea40dd 100644
--- a/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt
+++ b/app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt
@@ -37,5 +38,4 @@ class AppearanceSettingsViewModel(
   companion object {
     private val TAG = Log.tag(AppearanceSettingsViewModel::class)
-    private const val APK_DOWNLOAD_URL = "https://signal.org/android/apk"
   }

@@ -69,5 +69,5 @@ class AppearanceSettingsViewModel(
       AppearanceSettingsEvent.LanguageUnavailableWebsiteClicked -> {
         _state.update { it.copy(dialog = AppearanceSettingsState.Dialog.None) }
-        _actions.send(AppearanceSettingsAction.OpenBrowserLink(APK_DOWNLOAD_URL))
+        _actions.send(AppearanceSettingsAction.OpenBrowserLink(PlayStoreUtil.APK_DOWNLOAD_URL))
       }

```

### 5. `feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt`

```diff
diff --git a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt b/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt
index a8f562f..209bcf8 100644
--- a/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt
+++ b/feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt
@@ -1447,6 +1448,6 @@ private fun openUrl(context: Context, url: String) {
 /** Opens the Play Store app so the user can sign into it, falling back to the web store when it is not installed. */
 private fun openPlayStore(context: Context) {
-  val intent = Intent(Intent.ACTION_VIEW, "market://details?id=com.android.vending".toUri()).apply {
-    setPackage("com.android.vending")
+  val intent = PlayStoreUtil.createStoreListingIntent(PlayStoreUtil.PLAY_STORE_PACKAGE).apply {
+    setPackage(PlayStoreUtil.PLAY_STORE_PACKAGE)
     if (context !is Activity) {
       addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
@@ -1457,5 +1458,5 @@ private fun openPlayStore(context: Context) {
     context.startActivity(intent)
   } catch (_: ActivityNotFoundException) {
-    openUrl(context, "https://play.google.com/store/apps/")
+    openUrl(context, PlayStoreUtil.PLAY_STORE_WEB_URL)
   }
 }
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute na raiz do pacote, no ambiente onde o clone estiver disponível. Caso o clone esteja em outro local, ajuste o caminho passado a git -C. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "repositorios/Signal-Android-claude-opus-5.5" show "2dd57038758b7630c028dcfd5eaf4e27acc0b11a:core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt"
git -C "repositorios/Signal-Android-claude-opus-5.5" show "2404e3769584de985a6e17e17c6ad8529daf9e2d:core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt"
git -C "repositorios/Signal-Android-claude-opus-5.5" diff --no-ext-diff 2dd57038758b7630c028dcfd5eaf4e27acc0b11a 2404e3769584de985a6e17e17c6ad8529daf9e2d -- "core/util/src/main/java/org/signal/core/util/PlayStoreUtil.kt" "app/src/main/java/org/thoughtcrime/securesms/util/PlayStoreUtil.java" "app/src/main/java/org/thoughtcrime/securesms/jobs/DeprecatedNotificationJob.kt" "app/src/main/java/org/thoughtcrime/securesms/components/settings/app/appearance/AppearanceSettingsViewModel.kt" "feature/registration/src/main/java/org/signal/registration/RegistrationNavigation.kt"
```

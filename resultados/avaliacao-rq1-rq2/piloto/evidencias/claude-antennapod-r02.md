# Claude Opus 5.5 · AntennaPod · R2

Busca HTTP/JSON de podcasts.

- Commit original `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc`.
- Commit pós-refatoração `58359170bfebf7dce0dc325f732c6a922491c07b`.
- Consulta local em `ferramentas/rq3-antennapod-claude.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java` | adicionado | [pós](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java) |
| `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java` | modificado | [pré](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java) · [pós](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java) |
| `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java` | modificado | [pré](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java) · [pós](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java) |
| `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java` | modificado | [pré](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java) · [pós](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Pós · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java`

[pós:22](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L22) · [pós:24](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L24) · [pós:26](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L26) · [pós:29](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L29) · [pós:33](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L33) · [pós:38](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L38) · [pós:40](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L40) · [pós:43](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L43) · [pós:52](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L52) · [pós:59](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L59) · [pós:64](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L64) · [pós:69](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L69) · [pós:73](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java#L73)

```
   22  public abstract class JsonPodcastSearcher implements PodcastSearcher {
   24      protected abstract String getSearchUrl(String encodedQuery);
   26      protected abstract List<PodcastSearchResult> parseSearchResults(JSONObject result)
   29      protected Request buildRequest(String url) {
   33      protected Scheduler getSearchScheduler() {
   38      public Single<List<PodcastSearchResult>> search(String query) {
   40              String formattedUrl = getSearchUrl(encodeQuery(query));
   43              try (Response response = client.newCall(buildRequest(formattedUrl)).execute()) {
   52                  podcasts = parseSearchResults(new JSONObject(response.body().string()));
   59                  .subscribeOn(getSearchScheduler())
   64      public Single<String> lookupUrl(String url) {
   69      public boolean urlNeedsLookup(String url) {
   73      protected static List<PodcastSearchResult> parseResultArray(JSONArray array, String titleKey,
```

### 2. Original · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java`

[pré:24](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L24) · [pré:73](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L73) · [pré:78](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L78)

```
   24      public Single<List<PodcastSearchResult>> search(String query) {
   73      public Single<String> lookupUrl(String url) {
   78      public boolean urlNeedsLookup(String url) {
```

### 2. Pós · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java`

[pós:12](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L12) · [pós:16](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L16) · [pós:21](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L21) · [pós:26](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L26) · [pós:30](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java#L30)

```
   12  public class FyydPodcastSearcher extends JsonPodcastSearcher {
   16      protected String getSearchUrl(String encodedQuery) {
   21      protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException, IOException {
   26          return parseResultArray(data, "title", "thumbImageURL", "xmlURL", "author", false);
   30      protected Scheduler getSearchScheduler() {
```

### 3. Original · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java`

[pré:31](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L31) · [pré:79](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L79) · [pré:82](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L82) · [pré:85](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L85) · [pré:111](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L111)

```
   31      public Single<List<PodcastSearchResult>> search(String query) {
   79      public Single<String> lookupUrl(String url) {
   82          final String lookupUrl = matcher.find() ? ("https://itunes.apple.com/lookup?id=" + matcher.group(1)) : url;
   85              Request.Builder httpReq = new Request.Builder().url(lookupUrl);
  111      public boolean urlNeedsLookup(String url) {
```

### 3. Pós · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java`

[pós:17](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L17) · [pós:25](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L25) · [pós:30](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L30) · [pós:32](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L32) · [pós:36](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L36) · [pós:39](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L39) · [pós:42](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L42) · [pós:68](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java#L68)

```
   17  public class ItunesPodcastSearcher extends JsonPodcastSearcher {
   25      protected String getSearchUrl(String encodedQuery) {
   30      protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException {
   32          return parseResultArray(j, "collectionName", "artworkUrl100", "feedUrl", "artistName", true);
   36      public Single<String> lookupUrl(String url) {
   39          final String lookupUrl = matcher.find() ? ("https://itunes.apple.com/lookup?id=" + matcher.group(1)) : url;
   42              Request.Builder httpReq = new Request.Builder().url(lookupUrl);
   68      public boolean urlNeedsLookup(String url) {
```

### 4. Original · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java`

[pré:35](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L35) · [pré:48](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L48) · [pré:79](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L79) · [pré:84](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L84) · [pré:93](https://github.com/Layssaoliveira26/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L93)

```
   35      public Single<List<PodcastSearchResult>> search(String query) {
   48                  Response response = client.newCall(buildAuthenticatedRequest(formattedUrl)).execute();
   79      public Single<String> lookupUrl(String url) {
   84      public boolean urlNeedsLookup(String url) {
   93      private Request buildAuthenticatedRequest(String url) {
```

### 4. Pós · `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java`

[pós:17](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L17) · [pós:24](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L24) · [pós:29](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L29) · [pós:31](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L31) · [pós:40](https://github.com/Layssaoliveira26/AntennaPod/blob/58359170bfebf7dce0dc325f732c6a922491c07b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java#L40)

```
   17  public class PodcastIndexPodcastSearcher extends JsonPodcastSearcher {
   24      protected String getSearchUrl(String encodedQuery) {
   29      protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException {
   31          return parseResultArray(j, "title", "image", "url", "author", true);
   40      protected Request buildRequest(String url) {
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java`

```diff
diff --git a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java
new file mode 100644
index 000000000..fd8def6f3
--- /dev/null
+++ b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java
@@ -0,0 +1,97 @@
+package de.danoeh.antennapod.net.discovery;
+
+import de.danoeh.antennapod.net.common.AntennapodHttpClient;
+import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
+import io.reactivex.rxjava3.core.Scheduler;
+import io.reactivex.rxjava3.core.Single;
+import io.reactivex.rxjava3.core.SingleOnSubscribe;
+import io.reactivex.rxjava3.schedulers.Schedulers;
+import okhttp3.OkHttpClient;
+import okhttp3.Request;
+import okhttp3.Response;
+import org.json.JSONArray;
+import org.json.JSONException;
+import org.json.JSONObject;
+
+import java.io.IOException;
+import java.io.UnsupportedEncodingException;
+import java.net.URLEncoder;
+import java.util.ArrayList;
+import java.util.List;
+
+public abstract class JsonPodcastSearcher implements PodcastSearcher {
+
+    protected abstract String getSearchUrl(String encodedQuery);
+
+    protected abstract List<PodcastSearchResult> parseSearchResults(JSONObject result)
+            throws JSONException, IOException;
+
+    protected Request buildRequest(String url) {
+        return new Request.Builder().url(url).build();
+    }
+
+    protected Scheduler getSearchScheduler() {
+        return Schedulers.io();
+    }
+
+    @Override
+    public Single<List<PodcastSearchResult>> search(String query) {
+        return Single.create((SingleOnSubscribe<List<PodcastSearchResult>>) subscriber -> {
+            String formattedUrl = getSearchUrl(encodeQuery(query));
+            OkHttpClient client = AntennapodHttpClient.getHttpClient();
+            List<PodcastSearchResult> podcasts;
+            try (Response response = client.newCall(buildRequest(formattedUrl)).execute()) {
+                if (!response.isSuccessful()) {
+                    subscriber.onError(new IOException(response.toString()));
+                    return;
+                }
+                if (response.body() == null) {
+                    subscriber.onError(new IOException("Null response"));
+                    return;
+                }
+                podcasts = parseSearchResults(new JSONObject(response.body().string()));
+            } catch (IOException | JSONException e) {
+                subscriber.onError(e);
+                return;
+            }
+            subscriber.onSuccess(podcasts);
+        })
+                .subscribeOn(getSearchScheduler())
+                .observeOn(AndroidSchedulers.mainThread());
+    }
+
+    @Override
+    public Single<String> lookupUrl(String url) {
+        return Single.just(url);
+    }
+
+    @Override
+    public boolean urlNeedsLookup(String url) {
+        return false;
+    }
+
+    protected static List<PodcastSearchResult> parseResultArray(JSONArray array, String titleKey,
+            String imageUrlKey, String feedUrlKey, String authorKey, boolean requireFeedUrl) throws JSONException {
+        List<PodcastSearchResult> podcasts = new ArrayList<>();
+        for (int i = 0; i < array.length(); i++) {
+            JSONObject podcastJson = array.getJSONObject(i);
+            if (requireFeedUrl && !podcastJson.has(feedUrlKey)) {
+                continue;
+            }
+            String title = podcastJson.optString(titleKey, "Unknown");
+            String imageUrl = podcastJson.optString(imageUrlKey, "");
+            String feedUrl = podcastJson.optString(feedUrlKey, "");
+            String author = podcastJson.optString(authorKey, "Unknown");
+            podcasts.add(new PodcastSearchResult(title, imageUrl, feedUrl, author));
+        }
+        return podcasts;
+    }
+
+    private static String encodeQuery(String query) {
+        try {
+            return URLEncoder.encode(query, "UTF-8");
+        } catch (UnsupportedEncodingException e) {
+            return query;
+        }
+    }
+}
```

### 2. `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java`

```diff
diff --git a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java
index 82a81bdd5..d09eb53d7 100644
--- a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java
+++ b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java
@@ -1,12 +1,6 @@
 package de.danoeh.antennapod.net.discovery;

-import de.danoeh.antennapod.net.common.AntennapodHttpClient;
-import io.reactivex.rxjava3.core.Single;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.core.SingleOnSubscribe;
+import io.reactivex.rxjava3.core.Scheduler;
 import io.reactivex.rxjava3.schedulers.Schedulers;
-import okhttp3.OkHttpClient;
-import okhttp3.Request;
-import okhttp3.Response;
 import org.json.JSONArray;
 import org.json.JSONException;
@@ -14,68 +8,26 @@ import org.json.JSONObject;

 import java.io.IOException;
-import java.io.UnsupportedEncodingException;
-import java.net.URLEncoder;
-import java.util.ArrayList;
 import java.util.List;

-public class FyydPodcastSearcher implements PodcastSearcher {
+public class FyydPodcastSearcher extends JsonPodcastSearcher {
     private static final String FYYD_API_URL = "https://api.fyyd.de/0.2/search/podcast?title=%s&count=10";

-    public Single<List<PodcastSearchResult>> search(String query) {
-        return Single.create((SingleOnSubscribe<List<PodcastSearchResult>>) subscriber -> {
-            String encodedQuery;
-            try {
-                encodedQuery = URLEncoder.encode(query, "UTF-8");
-            } catch (UnsupportedEncodingException e) {
-                encodedQuery = query;
-            }
-            String formattedUrl = String.format(FYYD_API_URL, encodedQuery);
-
-            OkHttpClient client = AntennapodHttpClient.getHttpClient();
-            Request.Builder httpReq = new Request.Builder().url(formattedUrl);
-            ArrayList<PodcastSearchResult> searchResults = new ArrayList<>();
-            try (Response response = client.newCall(httpReq.build()).execute()) {
-                if (!response.isSuccessful()) {
-                    subscriber.onError(new IOException(response.toString()));
-                    return;
-                }
-                if (response.body() == null) {
-                    subscriber.onError(new IOException("Null response"));
-                    return;
-                }
-                String resultString = response.body().string();
-                JSONObject result = new JSONObject(resultString);
-                JSONArray data = result.optJSONArray("data");
-                if (data == null) {
-                    subscriber.onError(new IOException("Null response"));
-                    return;
-                }
-
-                for (int i = 0; i < data.length(); i++) {
-                    JSONObject podcastJson = data.getJSONObject(i);
-                    String title = podcastJson.optString("title", "Unknown");
-                    String imageUrl = podcastJson.optString("thumbImageURL", "");
-                    String feedUrl = podcastJson.optString("xmlURL", "");
-                    String author = podcastJson.optString("author", "Unknown");
-                    searchResults.add(new PodcastSearchResult(title, imageUrl, feedUrl, author));
-                }
-            } catch (IOException | JSONException e) {
-                subscriber.onError(e);
-                return;
-            }
-            subscriber.onSuccess(searchResults);
-        })
-                .subscribeOn(Schedulers.computation())
-                .observeOn(AndroidSchedulers.mainThread());
+    @Override
+    protected String getSearchUrl(String encodedQuery) {
+        return String.format(FYYD_API_URL, encodedQuery);
     }

     @Override
-    public Single<String> lookupUrl(String url) {
-        return Single.just(url);
+    protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException, IOException {
+        JSONArray data = result.optJSONArray("data");
+        if (data == null) {
+            throw new IOException("Null response");
+        }
+        return parseResultArray(data, "title", "thumbImageURL", "xmlURL", "author", false);
     }

     @Override
-    public boolean urlNeedsLookup(String url) {
-        return false;
+    protected Scheduler getSearchScheduler() {
+        return Schedulers.computation();
     }

```

### 3. `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java`

```diff
diff --git a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java
index 1d9bcbfa1..b674afb02 100644
--- a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java
+++ b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java
@@ -3,7 +3,4 @@ package de.danoeh.antennapod.net.discovery;
 import de.danoeh.antennapod.net.common.AntennapodHttpClient;
 import io.reactivex.rxjava3.core.Single;
-import io.reactivex.rxjava3.core.SingleOnSubscribe;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.schedulers.Schedulers;
 import okhttp3.OkHttpClient;
 import okhttp3.Request;
@@ -14,12 +11,9 @@ import org.json.JSONObject;

 import java.io.IOException;
-import java.io.UnsupportedEncodingException;
-import java.net.URLEncoder;
-import java.util.ArrayList;
 import java.util.List;
 import java.util.regex.Matcher;
 import java.util.regex.Pattern;

-public class ItunesPodcastSearcher implements PodcastSearcher {
+public class ItunesPodcastSearcher extends JsonPodcastSearcher {
     private static final String ITUNES_API_URL = "https://itunes.apple.com/search?media=podcast&term=%s";
     private static final String PATTERN_BY_ID = ".*/podcasts\\.apple\\.com/.*/podcast/.*/id(\\d+).*";
@@ -29,49 +23,12 @@ public class ItunesPodcastSearcher implements PodcastSearcher {

     @Override
-    public Single<List<PodcastSearchResult>> search(String query) {
-        return Single.create((SingleOnSubscribe<List<PodcastSearchResult>>) subscriber -> {
-            String encodedQuery;
-            try {
-                encodedQuery = URLEncoder.encode(query, "UTF-8");
-            } catch (UnsupportedEncodingException e) {
-                // this won't ever be thrown
-                encodedQuery = query;
-            }
-
-            String formattedUrl = String.format(ITUNES_API_URL, encodedQuery);
-
-            OkHttpClient client = AntennapodHttpClient.getHttpClient();
-            Request.Builder httpReq = new Request.Builder()
-                    .url(formattedUrl);
-            List<PodcastSearchResult> podcasts = new ArrayList<>();
-            try {
-                Response response = client.newCall(httpReq.build()).execute();
-
-                if (response.isSuccessful()) {
-                    String resultString = response.body().string();
-                    JSONObject result = new JSONObject(resultString);
-                    JSONArray j = result.getJSONArray("results");
+    protected String getSearchUrl(String encodedQuery) {
+        return String.format(ITUNES_API_URL, encodedQuery);
+    }

-                    for (int i = 0; i < j.length(); i++) {
-                        JSONObject podcastJson = j.getJSONObject(i);
-                        if (!podcastJson.has("feedUrl")) {
-                            continue;
-                        }
-                        String title = podcastJson.optString("collectionName", "Unknown");
-                        String imageUrl = podcastJson.optString("artworkUrl100", "");
-                        String feedUrl = podcastJson.optString("feedUrl", "");
-                        String author = podcastJson.optString("artistName", "Unknown");
-                        podcasts.add(new PodcastSearchResult(title, imageUrl, feedUrl, author));
-                    }
-                } else {
-                    subscriber.onError(new IOException(response.toString()));
-                }
-            } catch (IOException | JSONException e) {
-                subscriber.onError(e);
-            }
-            subscriber.onSuccess(podcasts);
-        })
-                .subscribeOn(Schedulers.io())
-                .observeOn(AndroidSchedulers.mainThread());
+    @Override
+    protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException {
+        JSONArray j = result.getJSONArray("results");
+        return parseResultArray(j, "collectionName", "artworkUrl100", "feedUrl", "artistName", true);
     }

```

### 4. `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java`

```diff
diff --git a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java
index 9b3814d28..84751ace1 100644
--- a/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java
+++ b/net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java
@@ -1,5 +1,4 @@
 package de.danoeh.antennapod.net.discovery;

-import de.danoeh.antennapod.net.common.AntennapodHttpClient;
 import de.danoeh.antennapod.net.common.UserAgentInterceptor;
 import org.json.JSONArray;
@@ -7,9 +6,5 @@ import org.json.JSONException;
 import org.json.JSONObject;

-import java.io.IOException;
-import java.io.UnsupportedEncodingException;
-import java.net.URLEncoder;
 import java.security.MessageDigest;
-import java.util.ArrayList;
 import java.util.Calendar;
 import java.util.Date;
@@ -18,13 +13,7 @@ import java.util.Locale;
 import java.util.TimeZone;

-import io.reactivex.rxjava3.core.Single;
-import io.reactivex.rxjava3.core.SingleOnSubscribe;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.schedulers.Schedulers;
-import okhttp3.OkHttpClient;
 import okhttp3.Request;
-import okhttp3.Response;

-public class PodcastIndexPodcastSearcher implements PodcastSearcher {
+public class PodcastIndexPodcastSearcher extends JsonPodcastSearcher {
     private static final String SEARCH_API_URL = "https://api.podcastindex.org/api/1.0/search/byterm?q=%s";

@@ -33,55 +22,12 @@ public class PodcastIndexPodcastSearcher implements PodcastSearcher {

     @Override
-    public Single<List<PodcastSearchResult>> search(String query) {
-        return Single.create((SingleOnSubscribe<List<PodcastSearchResult>>) subscriber -> {
-            String encodedQuery;
-            try {
-                encodedQuery = URLEncoder.encode(query, "UTF-8");
-            } catch (UnsupportedEncodingException e) {
-                // this won't ever be thrown
-                encodedQuery = query;
-            }
-            String formattedUrl = String.format(SEARCH_API_URL, encodedQuery);
-            List<PodcastSearchResult> podcasts = new ArrayList<>();
-            try {
-                OkHttpClient client = AntennapodHttpClient.getHttpClient();
-                Response response = client.newCall(buildAuthenticatedRequest(formattedUrl)).execute();
-
-                if (response.isSuccessful()) {
-                    String resultString = response.body().string();
-                    JSONObject result = new JSONObject(resultString);
-                    JSONArray j = result.getJSONArray("feeds");
-
-                    for (int i = 0; i < j.length(); i++) {
-                        JSONObject podcastJson = j.getJSONObject(i);
-                        if (!podcastJson.has("url")) {
-                            continue;
-                        }
-                        String title = podcastJson.optString("title", "Unknown");
-                        String imageUrl = podcastJson.optString("image", "");
-                        String feedUrl = podcastJson.optString("url", "");
-                        String author = podcastJson.optString("author", "Unknown");
-                        podcasts.add(new PodcastSearchResult(title, imageUrl, feedUrl, author));
-                    }
-                } else {
-                    subscriber.onError(new IOException(response.toString()));
-                }
-            } catch (IOException | JSONException e) {
-                subscriber.onError(e);
-            }
-            subscriber.onSuccess(podcasts);
-        })
-                .subscribeOn(Schedulers.io())
-                .observeOn(AndroidSchedulers.mainThread());
-    }
-
-    @Override
-    public Single<String> lookupUrl(String url) {
-        return Single.just(url);
+    protected String getSearchUrl(String encodedQuery) {
+        return String.format(SEARCH_API_URL, encodedQuery);
     }

     @Override
-    public boolean urlNeedsLookup(String url) {
-        return false;
+    protected List<PodcastSearchResult> parseSearchResults(JSONObject result) throws JSONException {
+        JSONArray j = result.getJSONArray("feeds");
+        return parseResultArray(j, "title", "image", "url", "author", true);
     }

@@ -91,5 +37,6 @@ public class PodcastIndexPodcastSearcher implements PodcastSearcher {
     }

-    private Request buildAuthenticatedRequest(String url) {
+    @Override
+    protected Request buildRequest(String url) {
         Calendar calendar = Calendar.getInstance(TimeZone.getTimeZone("UTC"));
         calendar.clear();
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-antennapod-claude.git" show "f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc:net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java"
git -C "ferramentas/rq3-antennapod-claude.git" show "58359170bfebf7dce0dc325f732c6a922491c07b:net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java"
git -C "ferramentas/rq3-antennapod-claude.git" diff --no-ext-diff f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc 58359170bfebf7dce0dc325f732c6a922491c07b -- "net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/JsonPodcastSearcher.java" "net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/FyydPodcastSearcher.java" "net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/ItunesPodcastSearcher.java" "net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java"
```

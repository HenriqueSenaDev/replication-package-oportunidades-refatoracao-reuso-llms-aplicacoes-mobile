# GPT-6.1 Sol Extra High · SeriesGuide · R3

Transições de estado em resultados de busca.

- Commit original `d80704ab561a411d17c9454330930281265b72b8`.
- Commit pós-refatoração `0a30992282897243bbc873e5e57a62c66e0ca3ca`.
- Consulta local em `ferramentas/rq3-seriesguide-gpt.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt) · [pós](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt) · [pós](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt) · [pós](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt) · [pós](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt` | modificado | [pré](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt) · [pós](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt`

[pré:10](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt#L10)

```
   10      val tmdbId: Int,
```

### 1. Pós · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt`

[pós:10](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt#L10) · [pós:19](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt#L19) · [pós:20](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt#L20) · [pós:26](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt#L26)

```
   10      val tmdbId: Int,
   19      internal fun setStateIfMatches(showTmdbId: Int, newState: Int): Boolean {
   20          if (tmdbId != showTmdbId) return false
   26      internal fun resetPendingAdd(): Boolean {
```

### 2. Original · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt`

[pré:27](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L27) · [pré:33](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L33) · [pré:43](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L43)

```
   27      fun setStateForTmdbId(showTmdbId: Int, newState: Int) {
   33                  if (item != null && item.tmdbId == showTmdbId) {
   43      fun setAllPendingNotAdded() {
```

### 2. Pós · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt`

[pós:27](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L27) · [pós:33](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L33) · [pós:42](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L42) · [pós:48](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt#L48)

```
   27      fun setStateForTmdbId(showTmdbId: Int, newState: Int) {
   33                  if (item?.setStateIfMatches(showTmdbId, newState) == true) {
   42      fun setAllPendingNotAdded() {
   48                  item?.resetPendingAdd()
```

### 3. Original · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt`

[pré:82](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L82) · [pré:85](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L85) · [pré:94](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L94)

```
   82      fun setStateForTmdbId(showTmdbId: Int, state: Int) {
   85              .filter { it.tmdbId == showTmdbId }
   94      fun setAllPendingNotAdded() {
```

### 3. Pós · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt`

[pós:82](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L82) · [pós:84](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L84) · [pós:91](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L91) · [pós:92](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt#L92)

```
   82      fun setStateForTmdbId(showTmdbId: Int, state: Int) {
   84          val matchingCount = searchResults.count { it.setStateIfMatches(showTmdbId, state) }
   91      fun setAllPendingNotAdded() {
   92          val matchingCount = searchResults.count { it.resetPendingAdd() }
```

### 4. Original · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt`

[pré:180](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L180) · [pré:224](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L224) · [pré:235](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L235) · [pré:247](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L247) · [pré:251](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L251) · [pré:313](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L313) · [pré:320](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L320) · [pré:328](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L328)

```
  180                                      result.tmdbId,
  224              adapter.setStateForTmdbId(event.showTmdbId, SearchResult.STATE_ADDING)
  235              adapter.setAllPendingNotAdded()
  247          adapter.setStateForTmdbId(showTmdbId, SearchResult.STATE_ADDED)
  251          adapter.setStateForTmdbId(showTmdbId, SearchResult.STATE_ADD)
  313                  if (item != null && item.tmdbId == showTmdbId) {
  320          fun setStateForTmdbId(showTmdbId: Int, state: Int) {
  328          fun setAllPendingNotAdded() {
```

### 4. Pós · `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt`

[pós:180](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L180) · [pós:224](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L224) · [pós:235](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L235) · [pós:247](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L247) · [pós:251](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L251) · [pós:309](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L309) · [pós:313](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L313) · [pós:320](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L320) · [pós:324](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt#L324)

```
  180                                      result.tmdbId,
  224              adapter.setStateForTmdbId(event.showTmdbId, SearchResult.STATE_ADDING)
  235              adapter.setAllPendingNotAdded()
  247          adapter.setStateForTmdbId(showTmdbId, SearchResult.STATE_ADDED)
  251          adapter.setStateForTmdbId(showTmdbId, SearchResult.STATE_ADD)
  309          fun setStateForTmdbId(showTmdbId: Int, state: Int) {
  313                  if (item?.setStateIfMatches(showTmdbId, state) == true) {
  320          fun setAllPendingNotAdded() {
  324                  item?.resetPendingAdd()
```

### 5. Original · `app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt`

[pré:91](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L91) · [pré:100](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L100) · [pré:109](https://github.com/HenriqueSenaDev/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L109)

```
   91      fun setStateForTmdbId(showTmdbId: Int, newState: Int) {
  100                  if (element.tmdbId == showTmdbId) {
  109      fun setAllPendingNotAdded() {
```

### 5. Pós · `app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt`

[pós:74](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L74) · [pós:80](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L80) · [pós:88](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L88) · [pós:94](https://github.com/HenriqueSenaDev/SeriesGuide/blob/0a30992282897243bbc873e5e57a62c66e0ca3ca/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt#L94)

```
   74      fun setStateForTmdbId(showTmdbId: Int, newState: Int) {
   80                      setStateIfMatches(showTmdbId, newState)
   88      fun setAllPendingNotAdded() {
   94                      resetPendingAdd()
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt
index caecd63a6..bd19acbf7 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt
@@ -16,4 +16,18 @@ data class SearchResult(
     var state: Int = STATE_ADD
 ) {
+    /** Returns whether this result matches, even if it already has [newState]. */
+    internal fun setStateIfMatches(showTmdbId: Int, newState: Int): Boolean {
+        if (tmdbId != showTmdbId) return false
+        state = newState
+        return true
+    }
+
+    /** Resets an unfinished add without changing results that have already been added. */
+    internal fun resetPendingAdd(): Boolean {
+        if (state != STATE_ADDING) return false
+        state = STATE_ADD
+        return true
+    }
+
     companion object {
         const val STATE_ADD: Int = 0
```

### 2. `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt
index 6fad6fdf2..c5ac3f198 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt
@@ -31,6 +31,5 @@ class SearchResultPagingAdapter(
             for (i in 0 until count) {
                 val item = it[i]
-                if (item != null && item.tmdbId == showTmdbId) {
-                    item.state = newState
+                if (item?.setStateIfMatches(showTmdbId, newState) == true) {
                     notifyItemChanged(i)
                     break
@@ -47,7 +46,5 @@ class SearchResultPagingAdapter(
             for (i in 0 until count) {
                 val item = it[i]
-                if (item != null && item.state == SearchResult.STATE_ADDING) {
-                    item.state = SearchResult.STATE_ADD
-                }
+                item?.resetPendingAdd()
             }
         }
```

### 3. `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt
index 97ab403ad..811a08b12 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt
@@ -82,9 +82,6 @@ class ShowsDiscoverAdapter(
     fun setStateForTmdbId(showTmdbId: Int, state: Int) {
         // multiple items may have the same TMDB id
-        val matching = searchResults.asSequence()
-            .filter { it.tmdbId == showTmdbId }
-            .onEach { it.state = state }
-            .toList()
-        if (matching.isNotEmpty()) {
+        val matchingCount = searchResults.count { it.setStateIfMatches(showTmdbId, state) }
+        if (matchingCount > 0) {
             notifyDataSetChanged()
         }
@@ -93,10 +90,6 @@ class ShowsDiscoverAdapter(
     @SuppressLint("NotifyDataSetChanged") // Too much work to track changed positions.
     fun setAllPendingNotAdded() {
-        val matching = searchResults
-            .asSequence()
-            .filter { it.state == SearchResult.STATE_ADDING }
-            .onEach { it.state = SearchResult.STATE_ADD }
-            .toList()
-        if (matching.isNotEmpty()) {
+        val matchingCount = searchResults.count { it.resetPendingAdd() }
+        if (matchingCount > 0) {
             notifyDataSetChanged()
         }
```

### 4. `app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt
index b99526838..fcde6c680 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt
@@ -307,21 +307,13 @@ class TraktAddFragment : Fragment() {
     ) : ArrayAdapter<SearchResult>(context, 0, objects) {

-        private fun getItemForShowTmdbId(showTmdbId: Int): SearchResult? {
+        fun setStateForTmdbId(showTmdbId: Int, state: Int) {
             val count = count
             for (i in 0 until count) {
                 val item = getItem(i)
-                if (item != null && item.tmdbId == showTmdbId) {
-                    return item
+                if (item?.setStateIfMatches(showTmdbId, state) == true) {
+                    notifyDataSetChanged()
+                    return
                 }
             }
-            return null
-        }
-
-        fun setStateForTmdbId(showTmdbId: Int, state: Int) {
-            val item = getItemForShowTmdbId(showTmdbId)
-            if (item != null) {
-                item.state = state
-                notifyDataSetChanged()
-            }
         }

@@ -330,7 +322,5 @@ class TraktAddFragment : Fragment() {
             for (i in 0 until count) {
                 val item = getItem(i)
-                if (item != null && item.state == SearchResult.STATE_ADDING) {
-                    item.state = SearchResult.STATE_ADD
-                }
+                item?.resetPendingAdd()
             }
             notifyDataSetChanged()
```

### 5. `app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt b/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt
index e1d0ce646..f00203185 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt
@@ -94,10 +77,6 @@ class SimilarShowsViewModel(
             // Make a copy (otherwise will modify the item instances used by the adapter).
             val modifiedResults = results.map {
-                it.copy()
-            }
-            // Set new state on affected shows.
-            for (element in modifiedResults) {
-                if (element.tmdbId == showTmdbId) {
-                    element.state = newState
+                it.copy().apply {
+                    setStateIfMatches(showTmdbId, newState)
                 }
             }
@@ -112,10 +91,6 @@ class SimilarShowsViewModel(
             // Make a copy (otherwise will modify the item instances used by the adapter).
             val modifiedResults = results.map {
-                it.copy()
-            }
-            // Set new state on affected shows.
-            for (element in modifiedResults) {
-                if (element.state == SearchResult.STATE_ADDING) {
-                    element.state = SearchResult.STATE_ADD
+                it.copy().apply {
+                    resetPendingAdd()
                 }
             }
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-seriesguide-gpt.git" show "d80704ab561a411d17c9454330930281265b72b8:app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt"
git -C "ferramentas/rq3-seriesguide-gpt.git" show "0a30992282897243bbc873e5e57a62c66e0ca3ca:app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt"
git -C "ferramentas/rq3-seriesguide-gpt.git" diff --no-ext-diff d80704ab561a411d17c9454330930281265b72b8 0a30992282897243bbc873e5e57a62c66e0ca3ca -- "app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResult.kt" "app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/SearchResultPagingAdapter.kt" "app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/ShowsDiscoverAdapter.kt" "app/src/main/java/com/battlelancer/seriesguide/shows/search/discover/TraktAddFragment.kt" "app/src/main/java/com/battlelancer/seriesguide/shows/search/similar/SimilarShowsViewModel.kt"
```

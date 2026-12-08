# Claude Opus 5.5 · SeriesGuide · R6

Datas relativas em consultas TMDB.

- Commit original `d80704ab561a411d17c9454330930281265b72b8`.
- Commit pós-refatoração `a93b9cd3020300b029ee7f8087dd570aaf6cea6f`.
- Consulta local em `ferramentas/rq3-seriesguide-claude.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt` | adicionado | [pós](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt` | modificado | [pré](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt) · [pós](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt` | modificado | [pré](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt) · [pós](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt` | modificado | [pré](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt) · [pós](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Pós · `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt`

[pós:13](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt#L13) · [pós:22](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt#L22) · [pós:24](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt#L24)

```
   13  object TmdbDates {
   22      fun daysFromNow(days: Int): TmdbDate {
   24          calendar.add(Calendar.DAY_OF_MONTH, days)
```

### 2. Original · `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt`

[pré:94](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L94) · [pré:97](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L97) · [pré:100](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L100) · [pré:107](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L107) · [pré:125](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L125) · [pré:126](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L126)

```
   94      private val dateNow: TmdbDate
   97      private val dateOneWeekAgo: TmdbDate
  100              calendar.add(Calendar.DAY_OF_MONTH, -7)
  107      suspend fun getShowsWithNewEpisodes(
  125              .air_date_lte(dateNow)
  126              .air_date_gte(dateOneWeekAgo)
```

### 2. Pós · `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt`

[pós:94](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L94) · [pós:112](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L112) · [pós:113](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt#L113)

```
   94      suspend fun getShowsWithNewEpisodes(
  112              .air_date_lte(TmdbDates.now())
  113              .air_date_gte(TmdbDates.daysFromNow(-7))
```

### 3. Original · `app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt`

[pré:52](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L52) · [pré:55](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L55) · [pré:58](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L58) · [pré:62](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L62) · [pré:65](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L65) · [pré:69](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L69) · [pré:72](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L72) · [pré:82](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L82) · [pré:146](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L146) · [pré:181](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L181) · 10 de 17 linhas localizadas no recorte.

```
   52      private val dateNow: TmdbDate
   55      private val dateOneMonthAgo: TmdbDate
   58              calendar.add(Calendar.DAY_OF_MONTH, -30)
   62      private val dateTomorrow: TmdbDate
   65              calendar.add(Calendar.DAY_OF_MONTH, 1)
   69      private val dateInOneMonth: TmdbDate
   72              calendar.add(Calendar.DAY_OF_MONTH, 30)
   82              val pair = buildMovieListCall(link, pageNumber)
  146      private fun buildMovieListCall(
  181                      .release_date_lte(dateNow)
```

### 3. Pós · `app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt`

[pós:56](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L56) · [pós:112](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L112) · [pós:147](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L147) · [pós:148](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L148) · [pós:155](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L155) · [pós:156](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L156) · [pós:165](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L165) · [pós:166](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L166) · [pós:175](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L175) · [pós:176](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt#L176)

```
   56              val pair = buildMovieListCall(link, pageNumber)
  112      private fun buildMovieListCall(
  147                      .release_date_lte(TmdbDates.now())
  148                      .release_date_gte(TmdbDates.daysFromNow(-30))
  155                      .release_date_lte(TmdbDates.now())
  156                      .release_date_gte(TmdbDates.daysFromNow(-30))
  165                      .release_date_lte(TmdbDates.now())
  166                      .release_date_gte(TmdbDates.daysFromNow(-30))
  175                      .release_date_gte(TmdbDates.daysFromNow(1))
  176                      .release_date_lte(TmdbDates.daysFromNow(30))
```

### 4. Original · `app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt`

[pré:37](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L37) · [pré:40](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L40) · [pré:43](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L43) · [pré:47](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L47) · [pré:59](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L59) · [pré:60](https://github.com/Layssaoliveira26/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L60)

```
   37      private val dateNow: TmdbDate
   40      private val dateOneMonthAgo: TmdbDate
   43              calendar.add(Calendar.DAY_OF_MONTH, -30)
   47      override fun loadInBackground(): Result {
   59              .release_date_lte(dateNow)
   60              .release_date_gte(dateOneMonthAgo)
```

### 4. Pós · `app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt`

[pós:35](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L35) · [pós:47](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L47) · [pós:48](https://github.com/Layssaoliveira26/SeriesGuide/blob/a93b9cd3020300b029ee7f8087dd570aaf6cea6f/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt#L48)

```
   35      override fun loadInBackground(): Result {
   47              .release_date_lte(TmdbDates.now())
   48              .release_date_gte(TmdbDates.daysFromNow(-30))
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt b/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt
new file mode 100644
index 000000000..6f2bd6858
--- /dev/null
+++ b/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt
@@ -0,0 +1,27 @@
+// SPDX-License-Identifier: GPL-3.0-or-later
+// SPDX-FileCopyrightText: Copyright © 2026 Uwe Trottmann <uwe@uwetrottmann.com>
+
+package com.battlelancer.seriesguide.tmdbapi
+
+import com.uwetrottmann.tmdb2.entities.TmdbDate
+import java.util.Calendar
+import java.util.Date
+
+/**
+ * Builds [TmdbDate] values relative to the current time, for example for discover filters.
+ */
+object TmdbDates {
+
+    /** The current date. */
+    fun now(): TmdbDate = TmdbDate(Date())
+
+    /**
+     * The date [days] from now in the default time zone. Use a negative value for dates in the
+     * past.
+     */
+    fun daysFromNow(days: Int): TmdbDate {
+        val calendar = Calendar.getInstance()
+        calendar.add(Calendar.DAY_OF_MONTH, days)
+        return TmdbDate(calendar.time)
+    }
+}
```

### 2. `app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt b/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt
index ce6a9b629..94023228d 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt
@@ -92,14 +89,4 @@ class TmdbTools2 {
     }

-    private val dateNow: TmdbDate
-        get() = TmdbDate(Date())
-
-    private val dateOneWeekAgo: TmdbDate
-        get() {
-            val calendar = Calendar.getInstance()
-            calendar.add(Calendar.DAY_OF_MONTH, -7)
-            return TmdbDate(calendar.time)
-        }
-
     /**
      * Returns null if network call fails.
@@ -123,6 +110,6 @@ class TmdbTools2 {
             watchRegion
         )
-            .air_date_lte(dateNow)
-            .air_date_gte(dateOneWeekAgo)
+            .air_date_lte(TmdbDates.now())
+            .air_date_gte(TmdbDates.daysFromNow(-7))
         return builder.build()
             .awaitResponse("get shows w new episodes")
```

### 3. `app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt b/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt
index 291e193c3..f968b5633 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt
@@ -8,6 +8,8 @@ import androidx.paging.PagingSource
 import androidx.paging.PagingState
 import com.battlelancer.seriesguide.R
+import com.battlelancer.seriesguide.tmdbapi.TmdbDates
 import com.battlelancer.seriesguide.util.Errors
-import com.uwetrottmann.androidutils.AndroidUtils
+import com.battlelancer.seriesguide.util.ForwardPaging
+import com.battlelancer.seriesguide.util.ServiceErrorMessages
 import com.uwetrottmann.tmdb2.Tmdb
 import com.uwetrottmann.tmdb2.entities.BaseMovie
@@ -50,28 +48,4 @@ class TmdbMoviesDataSource(
     )

-    private val dateNow: TmdbDate
-        get() = TmdbDate(Date())
-
-    private val dateOneMonthAgo: TmdbDate
-        get() {
-            val calendar = Calendar.getInstance()
-            calendar.add(Calendar.DAY_OF_MONTH, -30)
-            return TmdbDate(calendar.time)
-        }
-
-    private val dateTomorrow: TmdbDate
-        get() {
-            val calendar = Calendar.getInstance()
-            calendar.add(Calendar.DAY_OF_MONTH, 1)
-            return TmdbDate(calendar.time)
-        }
-
-    private val dateInOneMonth: TmdbDate
-        get() {
-            val calendar = Calendar.getInstance()
-            calendar.add(Calendar.DAY_OF_MONTH, 30)
-            return TmdbDate(calendar.time)
-        }
-
     override suspend fun load(params: LoadParams<Int>): LoadResult<Int, BaseMovie> {
         val pageNumber = params.key ?: 1
@@ -179,6 +145,6 @@ class TmdbMoviesDataSource(
                 builder
                     .with_release_type(DiscoverFilter(AND, ReleaseType.DIGITAL))
-                    .release_date_lte(dateNow)
-                    .release_date_gte(dateOneMonthAgo)
+                    .release_date_lte(TmdbDates.now())
+                    .release_date_gte(TmdbDates.daysFromNow(-30))
             }

@@ -187,6 +153,6 @@ class TmdbMoviesDataSource(
                 builder
                     .with_release_type(DiscoverFilter(AND, ReleaseType.PHYSICAL))
-                    .release_date_lte(dateNow)
-                    .release_date_gte(dateOneMonthAgo)
+                    .release_date_lte(TmdbDates.now())
+                    .release_date_gte(TmdbDates.daysFromNow(-30))
             }

@@ -197,6 +163,6 @@ class TmdbMoviesDataSource(
                         DiscoverFilter(OR, ReleaseType.THEATRICAL, ReleaseType.THEATRICAL_LIMITED)
                     )
-                    .release_date_lte(dateNow)
-                    .release_date_gte(dateOneMonthAgo)
+                    .release_date_lte(TmdbDates.now())
+                    .release_date_gte(TmdbDates.daysFromNow(-30))
             }

@@ -207,6 +173,6 @@ class TmdbMoviesDataSource(
                         DiscoverFilter(OR, ReleaseType.THEATRICAL, ReleaseType.THEATRICAL_LIMITED)
                     )
-                    .release_date_gte(dateTomorrow)
-                    .release_date_lte(dateInOneMonth)
+                    .release_date_gte(TmdbDates.daysFromNow(1))
+                    .release_date_lte(TmdbDates.daysFromNow(30))
             }
         }
```

### 4. `app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt b/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt
index c18fd8639..97a07d9d4 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt
@@ -7,13 +7,11 @@ import android.content.Context
 import com.battlelancer.seriesguide.R
 import com.battlelancer.seriesguide.SgApp
+import com.battlelancer.seriesguide.tmdbapi.TmdbDates
 import com.battlelancer.seriesguide.util.Errors
-import com.uwetrottmann.androidutils.AndroidUtils
+import com.battlelancer.seriesguide.util.ServiceErrorMessages
 import com.uwetrottmann.androidutils.GenericSimpleLoader
 import com.uwetrottmann.tmdb2.Tmdb
 import com.uwetrottmann.tmdb2.entities.DiscoverFilter
-import com.uwetrottmann.tmdb2.entities.TmdbDate
 import com.uwetrottmann.tmdb2.enumerations.ReleaseType
-import java.util.Calendar
-import java.util.Date

 /**
@@ -35,14 +33,4 @@ class MoviesDiscoverLoader(context: Context) :
     private val uiMovieBuilder = UiMovieBuilder(context)

-    private val dateNow: TmdbDate
-        get() = TmdbDate(Date())
-
-    private val dateOneMonthAgo: TmdbDate
-        get() {
-            val calendar = Calendar.getInstance()
-            calendar.add(Calendar.DAY_OF_MONTH, -30)
-            return TmdbDate(calendar.time)
-        }
-
     override fun loadInBackground(): Result {
         val languageCode = MoviesSettings.getMoviesLanguage(context)
@@ -57,6 +45,6 @@ class MoviesDiscoverLoader(context: Context) :
                 )
             )
-            .release_date_lte(dateNow)
-            .release_date_gte(dateOneMonthAgo)
+            .release_date_lte(TmdbDates.now())
+            .release_date_gte(TmdbDates.daysFromNow(-30))
             .language(languageCode)
             .region(regionCode)
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-seriesguide-claude.git" show "d80704ab561a411d17c9454330930281265b72b8:app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt"
git -C "ferramentas/rq3-seriesguide-claude.git" show "a93b9cd3020300b029ee7f8087dd570aaf6cea6f:app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt"
git -C "ferramentas/rq3-seriesguide-claude.git" diff --no-ext-diff d80704ab561a411d17c9454330930281265b72b8 a93b9cd3020300b029ee7f8087dd570aaf6cea6f -- "app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbDates.kt" "app/src/main/java/com/battlelancer/seriesguide/tmdbapi/TmdbTools2.kt" "app/src/main/java/com/battlelancer/seriesguide/movies/TmdbMoviesDataSource.kt" "app/src/main/java/com/battlelancer/seriesguide/movies/MoviesDiscoverLoader.kt"
```

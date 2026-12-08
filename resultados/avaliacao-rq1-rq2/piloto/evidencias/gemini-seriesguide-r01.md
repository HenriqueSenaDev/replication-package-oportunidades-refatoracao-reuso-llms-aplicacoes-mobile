# Gemini 4 Neon High · SeriesGuide · R1

Paginação e envio em lotes da Hexagon.

- Commit original `d80704ab561a411d17c9454330930281265b72b8`.
- Commit pós-refatoração `0af808a0cda052e8327d76525581ff07e07b66b7`.
- Consulta local em `ferramentas/rq3-seriesguide-gemini.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt` | adicionado | [pós](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt) · [pós](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt) · [pós](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt) · [pós](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt) |
| `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt` | modificado | [pré](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt) · [pós](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Pós · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt`

[pós:15](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L15) · [pós:17](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L17) · [pós:33](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L33) · [pós:39](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L39) · [pós:43](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L43) · [pós:44](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L44) · [pós:51](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L51) · [pós:57](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L57) · [pós:58](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L58) · [pós:72](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L72) · [pós:87](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L87) · [pós:89](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L89) · [pós:99](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L99) · [pós:106](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt#L106) · 14 de 18 linhas localizadas no recorte.

```
   15  object HexagonSyncHelper {
   17      enum class PaginatedDownloadResult {
   33      inline fun <S, R, T> downloadPaginated(
   39          executePage: (service: S, cursor: String?) -> R?,
   43      ): PaginatedDownloadResult {
   44          var cursor: String? = null
   51                  return PaginatedDownloadResult.FAILED
   57                  val service = serviceProvider() ?: return PaginatedDownloadResult.FAILED
   58                  val response = executePage(service, cursor)
   72                      cursor = nextCursor
   87                      PaginatedDownloadResult.EMPTY_FIRST_PAGE
   89                      PaginatedDownloadResult.SUCCESS
   99          return PaginatedDownloadResult.SUCCESS
  106      inline fun <S, T> uploadInBatches(
```

### 2. Original · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt`

[pré:35](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L35) · [pré:38](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L38) · [pré:41](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L41) · [pré:52](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L52) · [pré:53](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L53) · [pré:58](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L58) · [pré:65](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L65) · [pré:66](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L66) · [pré:433](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L433) · [pré:437](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L437) · 10 de 21 linhas localizadas no recorte.

```
   35      fun downloadChangedFlags(tmdbIdsToShowIds: Map<Int, Long>): Boolean {
   38          Timber.d("downloadChangedFlags: since %s", lastSyncTime)
   41          var cursor: String? = null
   52                  if (!TextUtils.isEmpty(cursor)) {
   53                      request.setCursor(cursor)
   58                      Timber.d("downloadChangedFlags: response was null, nothing more to do")
   65                  if (response.cursor != null) {
   66                      cursor = response.cursor
  433      fun uploadFlags(showId: Long, showTmdbId: Int): Boolean {
  437              Timber.d("uploadFlags: uploading none for show %d", showId)
```

### 2. Pós · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt`

[pós:32](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L32) · [pós:35](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L35) · [pós:38](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L38) · [pós:44](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L44) · [pós:47](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L47) · [pós:48](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L48) · [pós:53](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L53) · [pós:172](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L172) · [pós:174](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L174) · [pós:175](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt#L175) · 10 de 24 linhas localizadas no recorte.

```
   32      fun downloadChangedFlags(tmdbIdsToShowIds: Map<Int, Long>): Boolean {
   35          Timber.d("downloadChangedFlags: since %s", lastSyncTime)
   38          val result = HexagonSyncHelper.downloadPaginated(
   44              executePage = { episodesService, cursor ->
   47                  if (!cursor.isNullOrEmpty()) {
   48                      request.setCursor(cursor)
   53              extractCursor = { it.cursor },
  172              PaginatedDownloadResult.FAILED -> DownloadFlagsResult.FAILED
  174              PaginatedDownloadResult.EMPTY_FIRST_PAGE -> DownloadFlagsResult.NO_DATA
  175              PaginatedDownloadResult.SUCCESS ->
```

### 3. Original · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt`

[pré:90](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L90) · [pré:108](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L108) · [pré:109](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L109) · [pré:120](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L120) · [pré:121](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L121) · [pré:160](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L160) · [pré:174](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L174) · [pré:377](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L377) · [pré:378](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L378) · [pré:400](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L400) · 10 de 13 linhas localizadas no recorte.

```
   90          var cursor: String? = null
  108                  if (!cursor.isNullOrEmpty()) {
  109                      request.cursor = cursor
  120                  if (response.cursor != null) {
  121                      cursor = response.cursor
  160          var cursor: String? = null
  174                  if (!cursor.isNullOrEmpty()) {
  377      fun uploadAll(): Boolean {
  378          Timber.d("uploadAll: uploading all shows")
  400              Timber.d("uploadAll: no shows to upload")
```

### 3. Pós · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt`

[pós:87](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L87) · [pós:93](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L93) · [pós:99](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L99) · [pós:100](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L100) · [pós:106](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L106) · [pós:148](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L148) · [pós:322](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L322) · [pós:323](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L323) · [pós:345](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L345) · [pós:368](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt#L368) · 10 de 15 linhas localizadas no recorte.

```
   87          return HexagonSyncHelper.downloadPaginated(
   93              executePage = { showsService, cursor ->
   99                  if (!cursor.isNullOrEmpty()) {
  100                      request.cursor = cursor
  106              extractCursor = { it.cursor },
  148                  val shows = mapLegacyShows(legacyShows) ?: return@downloadPaginated false
  322      fun uploadAll(): Boolean {
  323          Timber.d("uploadAll: uploading all shows")
  345              Timber.d("uploadAll: no shows to upload")
  368          return HexagonSyncHelper.uploadInBatches(
```

### 4. Original · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt`

[pré:64](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L64) · [pré:83](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L83) · [pré:84](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L84) · [pré:96](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L96) · [pré:97](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L97) · [pré:215](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L215) · [pré:216](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L216) · [pré:221](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L221)

```
   64          var cursor: String? = null
   83                  if (!TextUtils.isEmpty(cursor)) {
   84                      request.cursor = cursor
   96                  if (response.cursor != null) {
   97                      cursor = response.cursor
  215      fun uploadAll(): Boolean {
  216          Timber.d("uploadAll: uploading all movies")
  221              Timber.d("uploadAll: no movies to upload")
```

### 4. Pós · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt`

[pós:61](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L61) · [pós:67](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L67) · [pós:72](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L72) · [pós:73](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L73) · [pós:78](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L78) · [pós:184](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L184) · [pós:185](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L185) · [pós:190](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L190) · [pós:195](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt#L195)

```
   61          val result = HexagonSyncHelper.downloadPaginated(
   67              executePage = { moviesService, cursor ->
   72                  if (!cursor.isNullOrEmpty()) {
   73                      request.cursor = cursor
   78              extractCursor = { it.cursor },
  184      fun uploadAll(): Boolean {
  185          Timber.d("uploadAll: uploading all movies")
  190              Timber.d("uploadAll: no movies to upload")
  195          return HexagonSyncHelper.uploadInBatches(
```

### 5. Original · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt`

[pré:55](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L55) · [pré:66](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L66) · [pré:67](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L67) · [pré:76](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L76) · [pré:94](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L94) · [pré:214](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L214) · [pré:222](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L222) · [pré:293](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L293) · [pré:294](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L294) · [pré:324](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/d80704ab561a411d17c9454330930281265b72b8/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L324) · 10 de 13 linhas localizadas no recorte.

```
   55          var cursor: String? = null
   66                  if (!TextUtils.isEmpty(cursor)) {
   67                      request.cursor = cursor
   76                  cursor = response.cursor
   94          } while (!TextUtils.isEmpty(cursor)) // fetch next batch
  214          var cursor: String? = null
  222                  if (!TextUtils.isEmpty(cursor)) {
  293      fun uploadAll(): Boolean {
  294          Timber.d("uploadAll")
  324                  Timber.d("uploadAll: no items to upload for list %s.", listId)
```

### 5. Pós · `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt`

[pós:52](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L52) · [pós:58](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L58) · [pós:63](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L63) · [pós:64](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L64) · [pós:69](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L69) · [pós:264](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L264) · [pós:265](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L265) · [pós:273](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L273) · [pós:274](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L274) · [pós:277](https://github.com/Emilly-Pinheiro/SeriesGuide/blob/0af808a0cda052e8327d76525581ff07e07b66b7/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt#L277) · 10 de 19 linhas localizadas no recorte.

```
   52          val result = HexagonSyncHelper.downloadPaginated(
   58              executePage = { listsService, cursor ->
   63                  if (!cursor.isNullOrEmpty()) {
   64                      request.cursor = cursor
   69              extractCursor = { it.cursor },
  264      fun uploadAll(): Boolean {
  265          Timber.d("uploadAll")
  273          listsQuery.use { cursor ->
  274              while (cursor.moveToNext()) {
  277                  val listId = cursor.getString(ListsTools.Query.LIST_ID)
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt
new file mode 100644
index 000000000..5c09d8805
--- /dev/null
+++ b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt
@@ -0,0 +1,125 @@
+// SPDX-License-Identifier: GPL-3.0-or-later
+// SPDX-FileCopyrightText: Copyright © 2026 Uwe Trottmann <uwe@uwetrottmann.com>
+
+package com.battlelancer.seriesguide.sync
+
+import android.content.Context
+import com.battlelancer.seriesguide.util.Errors
+import com.uwetrottmann.androidutils.AndroidUtils
+import timber.log.Timber
+import java.io.IOException
+
+/**
+ * Shared helpers for Hexagon cursor-paginated downloads and chunked batch uploads.
+ */
+object HexagonSyncHelper {
+
+    enum class PaginatedDownloadResult {
+        SUCCESS,
+        EMPTY_FIRST_PAGE,
+        FAILED;
+
+        val isSuccess: Boolean
+            get() = this != FAILED
+    }
+
+    /**
+     * Downloads all cursor-paginated pages from a Hexagon endpoint, checking authentication
+     * (and optionally network connectivity) before each page and reporting IO/JSON errors.
+     *
+     * Stops when the server returns no cursor or an empty page, or immediately with
+     * [PaginatedDownloadResult.FAILED] if [onPage] returns `false`.
+     */
+    inline fun <S, R, T> downloadPaginated(
+        context: Context,
+        action: String,
+        checkNetwork: Boolean,
+        nullResponseIsError: Boolean,
+        serviceProvider: () -> S?,
+        executePage: (service: S, cursor: String?) -> R?,
+        extractItems: (R) -> List<T>?,
+        extractCursor: (R) -> String?,
+        onPage: (items: List<T>) -> Boolean
+    ): PaginatedDownloadResult {
+        var cursor: String? = null
+        var hasMore = true
+        var onFirstPage = true
+
+        while (hasMore) {
+            if (checkNetwork && !AndroidUtils.isNetworkConnected(context)) {
+                Timber.e("%s: no network connection", action)
+                return PaginatedDownloadResult.FAILED
+            }
+
+            val items: List<T>?
+            try {
+                // get service each time to check if auth was removed
+                val service = serviceProvider() ?: return PaginatedDownloadResult.FAILED
+                val response = executePage(service, cursor)
+                if (response == null) {
+                    if (nullResponseIsError) {
+                        Timber.e("%s: response was null", action)
+                        return PaginatedDownloadResult.FAILED
+                    } else {
+                        Timber.d("%s: response was null, done here", action)
+                        break
+                    }
+                }
+
+                items = extractItems(response)
+                val nextCursor = extractCursor(response)
+                if (!nextCursor.isNullOrEmpty()) {
+                    cursor = nextCursor
+                } else {
+                    hasMore = false
+                }
+            } catch (e: IOException) {
+                Errors.logAndReportHexagon(action, e)
+                return PaginatedDownloadResult.FAILED
+            } catch (e: IllegalArgumentException) {
+                // Note: JSON parser may throw IllegalArgumentException.
+                Errors.logAndReportHexagon(action, e)
+                return PaginatedDownloadResult.FAILED
+            }
+
+            if (items.isNullOrEmpty()) {
+                return if (onFirstPage) {
+                    PaginatedDownloadResult.EMPTY_FIRST_PAGE
+                } else {
+                    PaginatedDownloadResult.SUCCESS
+                }
+            }
+            onFirstPage = false
+
+            if (!onPage(items)) {
+                return PaginatedDownloadResult.FAILED
+            }
+        }
+
+        return PaginatedDownloadResult.SUCCESS
+    }
+
+    /**
+     * Uploads [items] to Hexagon in chunks of at most [maxBatchSize], re-checking authentication
+     * before each chunk and reporting IO errors.
+     */
+    inline fun <S, T> uploadInBatches(
+        items: List<T>,
+        maxBatchSize: Int,
+        action: String,
+        serviceProvider: () -> S?,
+        uploadChunk: (service: S, chunk: List<T>) -> Unit
+    ): Boolean {
+        for (chunk in items.chunked(maxBatchSize)) {
+            try {
+                // get service each time to check if auth was removed
+                val service = serviceProvider() ?: return false
+                uploadChunk(service, chunk)
+            } catch (e: IOException) {
+                Errors.logAndReportHexagon(action, e)
+                return false
+            }
+        }
+        return true
+    }
+}
```

### 2. `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt
index 0578e840d..87385b1aa 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt
@@ -14,12 +13,10 @@ import com.battlelancer.seriesguide.shows.database.SgShow2Helper
 import com.battlelancer.seriesguide.shows.database.ShowLastWatchedInfo
 import com.battlelancer.seriesguide.shows.episodes.EpisodeTools
-import com.battlelancer.seriesguide.util.Errors.Companion.logAndReportHexagon
+import com.battlelancer.seriesguide.sync.HexagonSyncHelper.PaginatedDownloadResult
 import com.google.api.client.util.DateTime
-import com.uwetrottmann.androidutils.AndroidUtils
 import com.uwetrottmann.seriesguide.backend.episodes.model.Episode
 import com.uwetrottmann.seriesguide.backend.episodes.model.SgCloudEpisode
 import com.uwetrottmann.seriesguide.backend.episodes.model.SgCloudEpisodeList
 import timber.log.Timber
-import java.io.IOException

 class HexagonEpisodeSync(
@@ -38,57 +35,31 @@ class HexagonEpisodeSync(
         Timber.d("downloadChangedFlags: since %s", lastSyncTime)

-        var episodes: List<SgCloudEpisode>?
-        var cursor: String? = null
-        var hasMoreEpisodes = true
         val showIdsToLastWatched: MutableMap<Long, ShowLastWatchedInfo> = HashMap()
-        while (hasMoreEpisodes) {
-            try {
-                // get service each time to check if auth was removed
-                val episodesService = hexagonTools.episodesService
-                    ?: return false
-
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get updated episodes",
+            checkNetwork = false,
+            nullResponseIsError = false,
+            serviceProvider = { hexagonTools.episodesService },
+            executePage = { episodesService, cursor ->
                 val request = episodesService.sgEpisodes
                     .setUpdatedSince(lastSyncTime) // use default server limit
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.setCursor(cursor)
                 }
-
-                val response = request.execute()
-                if (response == null) {
-                    Timber.d("downloadChangedFlags: response was null, nothing more to do")
-                    break
-                }
-
-                episodes = response.episodes
-
-                // check for more items
-                if (response.cursor != null) {
-                    cursor = response.cursor
-                } else {
-                    hasMoreEpisodes = false
-                }
-            } catch (e: IOException) {
-                logAndReportHexagon("get updated episodes", e)
-                return false
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                logAndReportHexagon("get updated episodes", e)
-                return false
-            }
-
-            if (episodes.isNullOrEmpty()) {
-                break
-            }
-
-            // Record the latest last watched time and episode ID for a show by taking the one with
-            // the latest updatedAt time.
-            for (episode in episodes) {
-                val showTmdbId: Int = episode.showTmdbId
-                val showId = tmdbIdsToShowIds[showTmdbId]
-                    ?: continue // ignore, show not added in this library
-
-                val watchedFlag: Int? = episode.watchedFlag
-                if (watchedFlag != null) {
-                    if (!EpisodeTools.isUnwatched(watchedFlag)) {
+                request.execute()
+            },
+            extractItems = { it.episodes },
+            extractCursor = { it.cursor },
+            onPage = { episodes ->
+                // Record the latest last watched time and episode ID for a show by taking the one
+                // with the latest updatedAt time.
+                for (episode in episodes) {
+                    val showTmdbId: Int = episode.showTmdbId
+                    val showId = tmdbIdsToShowIds[showTmdbId]
+                        ?: continue // ignore, show not added in this library
+
+                    val watchedFlag: Int? = episode.watchedFlag
+                    if (watchedFlag != null && !EpisodeTools.isUnwatched(watchedFlag)) {
                         val lastWatchedInfo = showIdsToLastWatched[showId]
                         // episodes returned in reverse chronological order, so just get the first time
@@ -169,131 +144,70 @@ class HexagonEpisodeSync(

     private fun downloadFlagsByTmdbId(showId: Long, showTmdbId: Int): DownloadFlagsResult {
-        var episodes: List<SgCloudEpisode>?
-        var onFirstPage = true
-        var hasMoreEpisodes = true
-        var cursor: String? = null
-
         var lastWatchedMs: Long? = null
-        while (hasMoreEpisodes) {
-            // abort if connection is lost
-            if (!AndroidUtils.isNetworkConnected(context)) {
-                Timber.e("downloadFlags: no network connection")
-                return DownloadFlagsResult.FAILED
-            }
-
-            try {
-                // get service each time to check if auth was removed
-                val episodesService = hexagonTools.episodesService
-                    ?: return DownloadFlagsResult.FAILED
-
-                // build request
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get episodes of show",
+            checkNetwork = true,
+            nullResponseIsError = true,
+            serviceProvider = { hexagonTools.episodesService },
+            executePage = { episodesService, cursor ->
                 val request = episodesService.sgEpisodes
                     .setShowTmdbId(showTmdbId) // use default server limit
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.setCursor(cursor)
                 }
-
-                // execute request
                 // If empty server should send status 200 and empty list, so no body is a failure
-                val response = request.execute()
-                    ?: return DownloadFlagsResult.FAILED
-
-                episodes = response.episodes
-
-                // check for more items
-                if (response.cursor != null) {
-                    cursor = response.cursor
-                } else {
-                    hasMoreEpisodes = false
-                }
-            } catch (e: IOException) {
-                logAndReportHexagon("get episodes of show", e)
-                return DownloadFlagsResult.FAILED
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                logAndReportHexagon("get episodes of show", e)
-                return DownloadFlagsResult.FAILED
-            }
-
-            if (episodes.isNullOrEmpty()) {
-                if (onFirstPage) {
-                    // If there is no data by TMDB ID at all, try again using TVDB ID.
-                    return DownloadFlagsResult.NO_DATA
-                } else {
-                    // no more updates to apply
-                    break
-                }
+                request.execute()
+            },
+            extractItems = { it.episodes },
+            extractCursor = { it.cursor },
+            onPage = { episodes ->
+                // Record last watched time by taking latest updatedAt of all watched/skipped episodes
+                lastWatchedMs = getLatestUpdatedAt(lastWatchedMs, episodes)
+                buildAndApplyEpisodeValuesFromCloud(showId, episodes)
+                true
             }
-            onFirstPage = false
-
-            // Record last watched time by taking latest updatedAt of all watched/skipped episodes
-            lastWatchedMs = getLatestUpdatedAt(lastWatchedMs, episodes)
-
-            buildAndApplyEpisodeValuesFromCloud(showId, episodes)
+        )
+        return when (result) {
+            PaginatedDownloadResult.FAILED -> DownloadFlagsResult.FAILED
+            // If there is no data by TMDB ID at all, try again using TVDB ID.
+            PaginatedDownloadResult.EMPTY_FIRST_PAGE -> DownloadFlagsResult.NO_DATA
+            PaginatedDownloadResult.SUCCESS ->
+                DownloadFlagsResult(success = true, noData = false, lastWatchedMs = lastWatchedMs)
         }
-
-        return DownloadFlagsResult(success = true, noData = false, lastWatchedMs = lastWatchedMs)
     }

     private fun downloadFlagsByTvdbId(showId: Long, showTvdbId: Int): DownloadFlagsResult {
-        var legacyEpisodes: List<Episode>?
-        var hasMoreEpisodes = true
-        var cursor: String? = null
-
         var lastWatchedMs: Long? = null
-        while (hasMoreEpisodes) {
-            // abort if connection is lost
-            if (!AndroidUtils.isNetworkConnected(context)) {
-                Timber.e("downloadFlags: no network connection")
-                return DownloadFlagsResult.FAILED
-            }
-
-            try {
-                // get service each time to check if auth was removed
-                val episodesService = hexagonTools.episodesService
-                    ?: return DownloadFlagsResult.FAILED
-
-                // build request
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get episodes of show",
+            checkNetwork = true,
+            nullResponseIsError = true,
+            serviceProvider = { hexagonTools.episodesService },
+            executePage = { episodesService, cursor ->
                 val request = episodesService.get()
                     .setShowTvdbId(showTvdbId) // use default server limit
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.setCursor(cursor)
                 }
-
-                // execute request
                 // If empty server should send status 200 and empty list, so no body is a failure
-                val response = request.execute()
-                    ?: return DownloadFlagsResult.FAILED
-
-                legacyEpisodes = response.episodes
-
-                // check for more items
-                if (response.cursor != null) {
-                    cursor = response.cursor
-                } else {
-                    hasMoreEpisodes = false
-                }
-            } catch (e: IOException) {
-                logAndReportHexagon("get episodes of show", e)
-                return DownloadFlagsResult.FAILED
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                logAndReportHexagon("get episodes of show", e)
-                return DownloadFlagsResult.FAILED
-            }
-
-            if (legacyEpisodes.isNullOrEmpty()) {
-                break // no (more) updates to apply
+                request.execute()
+            },
+            extractItems = { it.episodes },
+            extractCursor = { it.cursor },
+            onPage = { legacyEpisodes ->
+                val episodes = legacyEpisodes.map { it.toCloudEpisode() }
+                // Record last watched time by taking latest updatedAt of all watched/skipped episodes
+                lastWatchedMs = getLatestUpdatedAt(lastWatchedMs, episodes)
+                buildAndApplyEpisodeValuesFromCloud(showId, episodes)
+                true
             }
-
-            val episodes = legacyEpisodes.map { it.toCloudEpisode() }
-
-            // Record last watched time by taking latest updatedAt of all watched/skipped episodes
-            lastWatchedMs = getLatestUpdatedAt(lastWatchedMs, episodes)
-
-            buildAndApplyEpisodeValuesFromCloud(showId, episodes)
+        )
+        return if (result.isSuccess) {
+            DownloadFlagsResult(success = true, noData = false, lastWatchedMs = lastWatchedMs)
+        } else {
+            DownloadFlagsResult.FAILED
         }
-
-        return DownloadFlagsResult(success = true, noData = false, lastWatchedMs = lastWatchedMs)
     }

@@ -447,50 +361,34 @@ class HexagonEpisodeSync(

         // build list of episodes to upload
-        var episodes: MutableList<SgCloudEpisode> = ArrayList()
-        val count = episodesForSync.size
-        for (i in 0 until count) {
-            val episodeForSync = episodesForSync[i]
-
-            val episode = SgCloudEpisode()
-            episode.setSeasonNumber(episodeForSync.season)
-            episode.setEpisodeNumber(episodeForSync.number)
-
-            val watchedFlag = episodeForSync.watched
-            if (!EpisodeTools.isUnwatched(watchedFlag)) {
-                // Skipped or watched.
-                episode.setWatchedFlag(watchedFlag)
-                episode.setPlays(episodeForSync.plays)
-            }
-
-            if (episodeForSync.collected) {
-                episode.setIsInCollection(true)
-            }
-
-            episodes.add(episode)
-
-            // upload a batch
-            val isLast = i + 1 == count
-            if (episodes.size == MAX_BATCH_SIZE || isLast) {
-                val episodeList = SgCloudEpisodeList()
-                episodeList.setEpisodes(episodes)
-                episodeList.setShowTmdbId(showTmdbId)
-
-                try {
-                    // get service each time to check if auth was removed
-                    val episodesService = hexagonTools.episodesService
-                        ?: return false
-                    episodesService.saveSgEpisodes(episodeList).execute()
-                } catch (e: IOException) {
-                    // abort
-                    logAndReportHexagon("save episodes of show", e)
-                    return false
+        val episodes = episodesForSync.map { episodeForSync ->
+            SgCloudEpisode().apply {
+                seasonNumber = episodeForSync.season
+                episodeNumber = episodeForSync.number
+
+                val watchedFlag = episodeForSync.watched
+                if (!EpisodeTools.isUnwatched(watchedFlag)) {
+                    // Skipped or watched.
+                    this.watchedFlag = watchedFlag
+                    plays = episodeForSync.plays
                 }

-                // clear array
-                episodes = ArrayList()
+                if (episodeForSync.collected) {
+                    isInCollection = true
+                }
             }
         }

-        return true
+        return HexagonSyncHelper.uploadInBatches(
+            items = episodes,
+            maxBatchSize = MAX_BATCH_SIZE,
+            action = "save episodes of show",
+            serviceProvider = { hexagonTools.episodesService },
+            uploadChunk = { episodesService, chunk ->
+                val episodeList = SgCloudEpisodeList()
+                episodeList.episodes = chunk
+                episodeList.showTmdbId = showTmdbId
+                episodesService.saveSgEpisodes(episodeList).execute()
+            }
+        )
     }

```

### 3. `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt
index ded3d7d0c..3af450eac 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt
@@ -88,17 +85,11 @@ class HexagonShowSync @Inject constructor(
         lastSyncTime: DateTime
     ): Boolean {
-        var cursor: String? = null
-        var hasMoreShows = true
-        while (hasMoreShows) {
-            // abort if connection is lost
-            if (!AndroidUtils.isNetworkConnected(context)) {
-                Timber.e("download: no network connection")
-                return false
-            }
-
-            var shows: List<SgCloudShow>?
-            try {
-                // get service each time to check if auth was removed
-                val showsService = hexagonTools.showsService ?: return false
+        return HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get shows",
+            checkNetwork = true,
+            nullResponseIsError = true,
+            serviceProvider = { hexagonTools.showsService },
+            executePage = { showsService, cursor ->
                 val request = showsService.sgShows // use default server limit
                 if (hasMergedShows) {
@@ -158,62 +129,36 @@ class HexagonShowSync @Inject constructor(
         tmdbIdsToShowIds: Map<Int, Long>
     ): Boolean {
-        var cursor: String? = null
-        var hasMoreShows = true
-        while (hasMoreShows) {
-            // abort if connection is lost
-            if (!AndroidUtils.isNetworkConnected(context)) {
-                Timber.e("download: no network connection")
-                return false
-            }
-
-            var legacyShows: List<Show>?
-            try {
-                // get service each time to check if auth was removed
-                val showsService = hexagonTools.showsService ?: return false
+        return HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get legacy shows",
+            checkNetwork = true,
+            nullResponseIsError = true,
+            serviceProvider = { hexagonTools.showsService },
+            executePage = { showsService, cursor ->
                 val request = showsService.get() // use default server limit
                 if (!cursor.isNullOrEmpty()) {
                     request.cursor = cursor
                 }
-                val response = request.execute()
-                if (response == null) {
-                    // If empty API sends status 200 and empty list, so no body is a failure.
-                    Timber.e("download: response was null")
-                    return false
-                }
-                legacyShows = response.shows
-
-                // check for more items
-                if (response.cursor != null) {
-                    cursor = response.cursor
-                } else {
-                    hasMoreShows = false
-                }
-            } catch (e: IOException) {
-                logAndReportHexagon("get legacy shows", e)
-                return false
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                logAndReportHexagon("get legacy shows", e)
-                return false
-            }
-            if (legacyShows == null || legacyShows.isEmpty()) {
-                // nothing to do here
-                break
-            }
-            val shows = mapLegacyShows(legacyShows) ?: return false
-
-            // append updates for received shows if there isn't one,
-            // or appends shows not added locally
-            appendShowUpdates(
-                updates,
-                toUpdate,
-                removed,
-                toAdd,
-                shows,
-                tmdbIdsToShowIds,
+                // If empty API sends status 200 and empty list, so no body is a failure.
+                request.execute()
+            },
+            extractItems = { it.shows },
+            extractCursor = { it.cursor },
+            onPage = { legacyShows ->
+                val shows = mapLegacyShows(legacyShows) ?: return@downloadPaginated false
+                // append updates for received shows if there isn't one,
+                // or appends shows not added locally
+                appendShowUpdates(
+                    updates,
+                    toUpdate,
+                    removed,
+                    toAdd,
+                    shows,
+                    tmdbIdsToShowIds,
+                    true
+                )
                 true
-            )
-        }
-        return true
+            }
+        ).isSuccess
     }

@@ -421,18 +366,15 @@ class HexagonShowSync @Inject constructor(

         // Upload in batches
-        shows.chunked(MAX_BATCH_SIZE).forEach { chunk ->
-            val wrapper = SgCloudShowList()
-            wrapper.shows = chunk
-            try {
-                // get service each time to check if auth was removed
-                val showsService = hexagonTools.showsService ?: return false
+        return HexagonSyncHelper.uploadInBatches(
+            items = shows,
+            maxBatchSize = MAX_BATCH_SIZE,
+            action = "save shows",
+            serviceProvider = { hexagonTools.showsService },
+            uploadChunk = { showsService, chunk ->
+                val wrapper = SgCloudShowList()
+                wrapper.shows = chunk
                 showsService.saveSgShows(wrapper).execute()
-            } catch (e: IOException) {
-                logAndReportHexagon("save shows", e)
-                return false
             }
-        }
-
-        return true
+        )
     }

```

### 4. `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt
index 403ecf095..223589ff9 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt
@@ -60,137 +56,110 @@ internal class HexagonMovieSync(
         val newLastSyncTime = System.currentTimeMillis()

-        var movies: List<Movie>?
-        var hasMoreMovies = true
-        var cursor: String? = null
         var updatedCount = 0
         var removedCount = 0

-        while (hasMoreMovies) {
-            // abort if connection is lost
-            if (!AndroidUtils.isNetworkConnected(context)) {
-                Timber.e("download: no network connection")
-                return false
-            }
-
-            try {
-                // get service each time to check if auth was removed
-                val moviesService = hexagonTools.moviesService ?: return false
-
-                val request = moviesService.get()  // use default server limit
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get movies",
+            checkNetwork = true,
+            nullResponseIsError = false,
+            serviceProvider = { hexagonTools.moviesService },
+            executePage = { moviesService, cursor ->
+                val request = moviesService.get() // use default server limit
                 if (hasMergedMovies && lastSyncTime != null) {
                     request.updatedSince = lastSyncTime
                 }
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.cursor = cursor
                 }
-
-                val response = request.execute()
-                if (response == null) {
-                    // nothing more to do
-                    Timber.d("download: response was null, done here")
-                    break
-                }
-
-                movies = response.movies
-
-                if (response.cursor != null) {
-                    cursor = response.cursor
-                } else {
-                    hasMoreMovies = false
-                }
-            } catch (e: IOException) {
-                Errors.logAndReportHexagon("get movies", e)
-                return false
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                Errors.logAndReportHexagon("get movies", e)
-                return false
-            }
-
-            if (movies == null || movies.isEmpty()) {
-                // nothing more to do
-                break
-            }
-
-            val batch = ArrayList<ContentProviderOperation>()
-            for (movie in movies) {
-                if (localMovies.contains(movie.tmdbId)) {
-                    // movie is in database
-                    if (movie.isInCollection == false
-                        && movie.isInWatchlist == false
-                        && movie.isWatched == false) {
-                        // if no longer in watchlist, collection or watched: remove movie
-                        // note: this is backwards compatible with watched movies downloaded
-                        // by trakt as those will have a null watched flag on Cloud
-                        batch.add(
-                            ContentProviderOperation.newDelete(
-                                SeriesGuideContract.Movies.buildMovieUri(movie.tmdbId)
-                            ).build()
-                        )
-                        removedCount++
-                    } else {
-                        // update collection, watchlist and watched flags and plays
-                        val values = ContentValues().apply {
-                            putIfNotNull(
-                                movie.isInCollection,
-                                SeriesGuideContract.Movies.IN_COLLECTION
-                            )
-                            putIfNotNull(
-                                movie.isInWatchlist,
-                                SeriesGuideContract.Movies.IN_WATCHLIST
+                request.execute()
+            },
+            extractItems = { it.movies },
+            extractCursor = { it.cursor },
+            onPage = { movies ->
+                val batch = ArrayList<ContentProviderOperation>()
+                for (movie in movies) {
+                    if (localMovies.contains(movie.tmdbId)) {
+                        // movie is in database
+                        if (movie.isInCollection == false
+                            && movie.isInWatchlist == false
+                            && movie.isWatched == false) {
+                            // if no longer in watchlist, collection or watched: remove movie
+                            // note: this is backwards compatible with watched movies downloaded
+                            // by trakt as those will have a null watched flag on Cloud
+                            batch.add(
+                                ContentProviderOperation.newDelete(
+                                    SeriesGuideContract.Movies.buildMovieUri(movie.tmdbId)
+                                ).build()
                             )
-                            putIfNotNull(
-                                movie.isWatched,
-                                SeriesGuideContract.Movies.WATCHED
-                            )
-                            movie.isWatched?.let {
-                                if (it) {
-                                    // Watched.
-                                    // Note: plays may be null for legacy data. Protect against invalid data.
-                                    if (movie.plays != null && movie.plays >= 1) {
-                                        put(SeriesGuideContract.Movies.PLAYS, movie.plays)
+                            removedCount++
+                        } else {
+                            // update collection, watchlist and watched flags and plays
+                            val values = ContentValues().apply {
+                                putIfNotNull(
+                                    movie.isInCollection,
+                                    SeriesGuideContract.Movies.IN_COLLECTION
+                                )
+                                putIfNotNull(
+                                    movie.isInWatchlist,
+                                    SeriesGuideContract.Movies.IN_WATCHLIST
+                                )
+                                putIfNotNull(
+                                    movie.isWatched,
+                                    SeriesGuideContract.Movies.WATCHED
+                                )
+                                movie.isWatched?.let {
+                                    if (it) {
+                                        // Watched.
+                                        // Note: plays may be null for legacy data. Protect against invalid data.
+                                        if (movie.plays != null && movie.plays >= 1) {
+                                            put(SeriesGuideContract.Movies.PLAYS, movie.plays)
+                                        } else {
+                                            put(SeriesGuideContract.Movies.PLAYS, 1)
+                                        }
                                     } else {
-                                        put(SeriesGuideContract.Movies.PLAYS, 1)
+                                        // Not watched.
+                                        put(SeriesGuideContract.Movies.PLAYS, 0)
                                     }
-                                } else {
-                                    // Not watched.
-                                    put(SeriesGuideContract.Movies.PLAYS, 0)
                                 }
                             }
+                            batch.add(
+                                ContentProviderOperation.newUpdate(
+                                    SeriesGuideContract.Movies.buildMovieUri(movie.tmdbId)
+                                ).withValues(values).build()
+                            )
+                            updatedCount++
                         }
-                        batch.add(
-                            ContentProviderOperation.newUpdate(
-                                SeriesGuideContract.Movies.buildMovieUri(movie.tmdbId)
-                            ).withValues(values).build()
-                        )
-                        updatedCount++
-                    }
-                } else {
-                    // schedule movie to be added
-                    if (movie.isInCollection == true) {
-                        newCollectionMovies.add(movie.tmdbId)
-                    }
-                    if (movie.isInWatchlist == true) {
-                        newWatchlistMovies.add(movie.tmdbId)
-                    }
-                    if (movie.isWatched == true) {
-                        // Note: plays may be null for legacy data. Protect against invalid data.
-                        val plays = if (movie.plays != null && movie.plays >= 1) {
-                            movie.plays
-                        } else {
-                            1
+                    } else {
+                        // schedule movie to be added
+                        if (movie.isInCollection == true) {
+                            newCollectionMovies.add(movie.tmdbId)
+                        }
+                        if (movie.isInWatchlist == true) {
+                            newWatchlistMovies.add(movie.tmdbId)
+                        }
+                        if (movie.isWatched == true) {
+                            // Note: plays may be null for legacy data. Protect against invalid data.
+                            val plays = if (movie.plays != null && movie.plays >= 1) {
+                                movie.plays
+                            } else {
+                                1
+                            }
+                            newWatchedMoviesToPlays[movie.tmdbId] = plays
                         }
-                        newWatchedMoviesToPlays[movie.tmdbId] = plays
                     }
                 }
-            }

-            try {
-                DBUtils.applyInSmallBatches(context, batch)
-            } catch (e: OperationApplicationException) {
-                Timber.e(e, "download: applying movie updates failed")
-                return false
+                try {
+                    DBUtils.applyInSmallBatches(context, batch)
+                    true
+                } catch (e: OperationApplicationException) {
+                    Timber.e(e, "download: applying movie updates failed")
+                    false
+                }
             }
-
+        )
+        if (!result.isSuccess) {
+            return false
         }

@@ -224,18 +193,15 @@ internal class HexagonMovieSync(

         // Upload in batches
-        movies.chunked(MAX_BATCH_SIZE).forEach { chunk ->
-            val wrapper = MovieList()
-            wrapper.movies = chunk
-            try {
-                // get service each time to check if auth was removed
-                val moviesService = hexagonTools.moviesService ?: return false
+        return HexagonSyncHelper.uploadInBatches(
+            items = movies,
+            maxBatchSize = MAX_BATCH_SIZE,
+            action = "save movies",
+            serviceProvider = { hexagonTools.moviesService },
+            uploadChunk = { moviesService, chunk ->
+                val wrapper = MovieList()
+                wrapper.movies = chunk
                 moviesService.save(wrapper).execute()
-            } catch (e: IOException) {
-                Errors.logAndReportHexagon("save movies", e)
-                return false
             }
-        }
-
-        return true
+        )
     }

```

### 5. `app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt`

```diff
diff --git a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt
index d0c1394aa..c07060d1c 100644
--- a/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt
+++ b/app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt
@@ -52,45 +50,29 @@ class HexagonListsSync(
             return false
         }
-        var lists: List<SgList>?
-        var cursor: String? = null
-        do {
-            try {
-                // get service each time to check if auth was removed
-                val listsService = hexagonTools.listsService
-                    ?: return false // no longer signed in
-
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get lists",
+            checkNetwork = false,
+            nullResponseIsError = false,
+            serviceProvider = { hexagonTools.listsService },
+            executePage = { listsService, cursor ->
                 val request = listsService.get() // use default server limit
                 if (hasMergedLists && lastSyncTime != null) {
                     request.updatedSince = lastSyncTime
                 }
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.cursor = cursor
                 }
-
-                val response = request.execute()
-                if (response == null) {
-                    Timber.d("download: failed, response is null.")
-                    break
-                }
-
-                cursor = response.cursor
-                lists = response.lists
-            } catch (e: IOException) {
-                Errors.logAndReportHexagon("get lists", e)
-                return false
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                Errors.logAndReportHexagon("get lists", e)
-                return false
-            }
-
-            if (lists.isNullOrEmpty()) {
-                break // empty response, assume we are done
-            }
-
-            if (!doListsDatabaseUpdate(lists, localListIds, hasMergedLists)) {
-                return false // database update failed, abort
+                request.execute()
+            },
+            extractItems = { it.lists },
+            extractCursor = { it.cursor },
+            onPage = { lists ->
+                doListsDatabaseUpdate(lists, localListIds, hasMergedLists)
             }
-        } while (!TextUtils.isEmpty(cursor)) // fetch next batch
+        )
+        if (!result.isSuccess) {
+            return false
+        }

         if (hasMergedLists) {
@@ -212,38 +194,27 @@ class HexagonListsSync(
         // get list of ids of lists on hexagon
         val hexagonListIds = ArrayList<String>(localListIds.size)
-        var cursor: String? = null
-        do {
-            try {
-                // get service each time to check if auth was removed
-                val listsService = hexagonTools.listsService
-                    ?: return false // no longer signed in
-
+        val result = HexagonSyncHelper.downloadPaginated(
+            context = context,
+            action = "get list ids",
+            checkNetwork = false,
+            nullResponseIsError = true,
+            serviceProvider = { hexagonTools.listsService },
+            executePage = { listsService, cursor ->
                 val request = listsService.ids
-                if (!TextUtils.isEmpty(cursor)) {
+                if (!cursor.isNullOrEmpty()) {
                     request.cursor = cursor
                 }
-
-                val response = request.execute()
-                if (response == null) {
-                    Timber.d("pruneRemovedLists: failed, response is null.")
-                    return false
-                }
-
-                val listIds = response.listIds
-                if (listIds == null || listIds.isEmpty()) {
-                    break // empty response, assume we got all ids
-                }
+                request.execute()
+            },
+            extractItems = { it.listIds },
+            extractCursor = { it.cursor },
+            onPage = { listIds ->
                 hexagonListIds.addAll(listIds)
-
-                cursor = response.cursor
-            } catch (e: IOException) {
-                Errors.logAndReportHexagon("get list ids", e)
-                return false
-            } catch (e: IllegalArgumentException) {
-                // Note: JSON parser may throw IllegalArgumentException.
-                Errors.logAndReportHexagon("get list ids", e)
-                return false
+                true
             }
-        } while (!TextUtils.isEmpty(cursor)) // fetch next batch
+        )
+        if (!result.isSuccess) {
+            return false
+        }

         if (hexagonListIds.size <= 1) {
@@ -303,51 +271,42 @@ class HexagonListsSync(
         ) ?: return false // query failed

-        while (listsQuery.moveToNext()) {
-            val list = SgList()
-            // add list properties
-            val listId = listsQuery.getString(ListsTools.Query.LIST_ID)
-            val listName = listsQuery.getString(ListsTools.Query.NAME)
-            if (TextUtils.isEmpty(listId)) {
-                continue // skip, no list id
-            }
-            list.listId = listId
-            list.name = listName
-            val order = listsQuery.getInt(ListsTools.Query.ORDER)
-            if (order != 0) {
-                list.order = order
-            }
-            // add list items
-            val listItems = ListsTools.getListItems(context, listId)
-            if (listItems != null) {
-                list.listItems = listItems
-            } else {
-                Timber.d("uploadAll: no items to upload for list %s.", listId)
-            }
-
-            lists.add(list)
-
-            if (lists.size == LISTS_MAX_BATCH_SIZE || listsQuery.isLast) {
-                if (doUploadSomeLists(listsWrapper)) {
-                    lists.clear()
+        listsQuery.use { cursor ->
+            while (cursor.moveToNext()) {
+                val list = SgList()
+                // add list properties
+                val listId = cursor.getString(ListsTools.Query.LIST_ID)
+                val listName = cursor.getString(ListsTools.Query.NAME)
+                if (TextUtils.isEmpty(listId)) {
+                    continue // skip, no list id
+                }
+                list.listId = listId
+                list.name = listName
+                val order = cursor.getInt(ListsTools.Query.ORDER)
+                if (order != 0) {
+                    list.order = order
+                }
+                // add list items
+                val listItems = ListsTools.getListItems(context, listId)
+                if (listItems != null) {
+                    list.listItems = listItems
                 } else {
-                    return false // part upload failed, next sync will try again
+                    Timber.d("uploadAll: no items to upload for list %s.", listId)
                 }
+
+                lists.add(list)
             }
         }
-        listsQuery.close()
-
-        return true
-    }

-    private fun doUploadSomeLists(listsWrapper: SgListList): Boolean {
-        val listsService = hexagonTools.listsService
-            ?: return false // no longer signed in
-        return try {
-            listsService.save(listsWrapper).execute()
-            true
-        } catch (e: IOException) {
-            Errors.logAndReportHexagon("save lists", e)
-            false
-        }
+        return HexagonSyncHelper.uploadInBatches(
+            items = lists,
+            maxBatchSize = LISTS_MAX_BATCH_SIZE,
+            action = "save lists",
+            serviceProvider = { hexagonTools.listsService },
+            uploadChunk = { listsService, chunk ->
+                val listsWrapper = SgListList()
+                listsWrapper.lists = chunk
+                listsService.save(listsWrapper).execute()
+            }
+        )
     }

```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-seriesguide-gemini.git" show "d80704ab561a411d17c9454330930281265b72b8:app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt"
git -C "ferramentas/rq3-seriesguide-gemini.git" show "0af808a0cda052e8327d76525581ff07e07b66b7:app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt"
git -C "ferramentas/rq3-seriesguide-gemini.git" diff --no-ext-diff d80704ab561a411d17c9454330930281265b72b8 0af808a0cda052e8327d76525581ff07e07b66b7 -- "app/src/main/java/com/battlelancer/seriesguide/sync/HexagonSyncHelper.kt" "app/src/main/java/com/battlelancer/seriesguide/sync/HexagonEpisodeSync.kt" "app/src/main/java/com/battlelancer/seriesguide/sync/HexagonShowSync.kt" "app/src/main/java/com/battlelancer/seriesguide/sync/HexagonMovieSync.kt" "app/src/main/java/com/battlelancer/seriesguide/sync/HexagonListsSync.kt"
```

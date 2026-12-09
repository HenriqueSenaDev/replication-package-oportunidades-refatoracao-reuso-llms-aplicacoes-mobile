# Gemini 4 Neon High · AntennaPod · R13

Binding, invalidação e carga em telas Echo.

- Commit original `f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc`.
- Commit pós-refatoração `b5d318611039f1c6eef07241c51710e3ad08c334`.
- Consulta local em `ferramentas/rq3-antennapod-gemini.git`.

## Arquivos no recorte

| Caminho no repositório | Estado entre as revisões | Código completo |
|---|---|---|
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java) |
| `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java` | modificado | [pré](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java) · [pós](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java) |

## Localização dos símbolos e pontos de uso

Os números em cada bloco são linhas do arquivo naquela revisão. As entradas do pós incluem chamadas, declarações, heranças ou usos no próprio arquivo, conforme o trecho. A tabela de arquivos e os comandos ao final levam aos arquivos integrais.

### 1. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java`

[pré:39](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L39) · [pré:43](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L43)

```
   39      public void postInvalidate() {
   43      public abstract View getView();
```

### 1. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java`

[pós:24](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L24) · [pós:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L29) · [pós:51](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L51) · [pós:52](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L52) · [pós:55](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L55) · [pós:56](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L56) · [pós:59](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L59) · [pós:63](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java#L63)

```
   24      protected final SimpleEchoScreenBinding viewBinding;
   29          this.viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   51      public void postInvalidate() {
   52          viewBinding.backgroundImage.postInvalidate();
   55      public View getView() {
   56          return viewBinding.getRoot();
   59      protected <T> void loadAsync(String logTag, Callable<T> loader, Consumer<T> onLoaded) {
   63          disposable = Observable.fromCallable(loader)
```

### 2. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java`

[pré:11](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L11) · [pré:12](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L12) · [pré:15](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L15) · [pré:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L16) · [pré:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L17) · [pré:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L18) · [pré:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L19) · [pré:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L20) · [pré:21](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L21) · [pré:22](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L22) · 10 de 14 linhas localizadas no recorte.

```
   11  public class IntroScreen extends EchoScreen {
   12      private final SimpleEchoScreenBinding viewBinding;
   15          super(context);
   16          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   17          viewBinding.echoLogo.setVisibility(View.VISIBLE);
   18          viewBinding.aboveLabel.setText(R.string.echo_intro_your_year);
   19          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", EchoConfig.RELEASE_YEAR));
   20          viewBinding.belowLabel.setText(R.string.echo_intro_in_podcasts);
   21          viewBinding.smallLabel.setText(R.string.echo_intro_locally);
   22          viewBinding.backgroundImage.setImageDrawable(new BubbleBackground(context));
```

### 2. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java`

[pós:10](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L10) · [pós:13](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L13) · [pós:14](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L14) · [pós:15](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L15) · [pós:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L16) · [pós:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L17) · [pós:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L18) · [pós:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java#L19)

```
   10  public class IntroScreen extends EchoScreen {
   13          super(context, layoutInflater);
   14          viewBinding.echoLogo.setVisibility(View.VISIBLE);
   15          viewBinding.aboveLabel.setText(R.string.echo_intro_your_year);
   16          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", EchoConfig.RELEASE_YEAR));
   17          viewBinding.belowLabel.setText(R.string.echo_intro_in_podcasts);
   18          viewBinding.smallLabel.setText(R.string.echo_intro_locally);
   19          viewBinding.backgroundImage.setImageDrawable(new BubbleBackground(context));
```

### 3. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java`

[pré:12](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L12) · [pré:13](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L13) · [pré:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L16) · [pré:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L17) · [pré:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L18) · [pré:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L19) · [pré:23](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L23) · [pré:24](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L24) · [pré:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L29) · [pré:30](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L30) · 10 de 12 linhas localizadas no recorte.

```
   12  public class HoursPlayedScreen extends EchoScreen {
   13      private final SimpleEchoScreenBinding viewBinding;
   16          super(context);
   17          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   18          viewBinding.aboveLabel.setText(R.string.echo_hours_this_year);
   19          viewBinding.backgroundImage.setImageDrawable(new WaveformBackground(context));
   23          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", totalTime / 3600));
   24          viewBinding.belowLabel.setText(context.getResources()
   29      public View getView() {
   30          return viewBinding.getRoot();
```

### 3. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java`

[pós:10](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L10) · [pós:13](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L13) · [pós:14](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L14) · [pós:15](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L15) · [pós:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L19) · [pós:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java#L20)

```
   10  public class HoursPlayedScreen extends EchoScreen {
   13          super(context, layoutInflater);
   14          viewBinding.aboveLabel.setText(R.string.echo_hours_this_year);
   15          viewBinding.backgroundImage.setImageDrawable(new WaveformBackground(context));
   19          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", totalTime / 3600));
   20          viewBinding.belowLabel.setText(context.getResources()
```

### 4. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java`

[pré:23](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L23) · [pré:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L25) · [pré:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L29) · [pré:30](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L30) · [pré:31](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L31) · [pré:35](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L35) · [pré:36](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L36) · [pré:50](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L50) · [pré:51](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L51) · [pré:54](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L54) · 10 de 18 linhas localizadas no recorte.

```
   23  public class QueueScreen extends EchoScreen {
   25      private final SimpleEchoScreenBinding viewBinding;
   29          super(context);
   30          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   31          viewBinding.backgroundImage.setImageDrawable(new StripesBackground(context));
   35          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", queueSecondsLeft / 3600));
   36          viewBinding.belowLabel.setText(context.getResources().getQuantityString(
   50              viewBinding.aboveLabel.setText(R.string.echo_queue_title_clean);
   51              viewBinding.smallLabel.setText(
   54              viewBinding.aboveLabel.setText(R.string.echo_queue_title_many);
```

### 4. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java`

[pós:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L16) · [pós:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L20) · [pós:21](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L21) · [pós:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L25) · [pós:26](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L26) · [pós:40](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L40) · [pós:41](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L41) · [pós:44](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L44) · [pós:49](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L49) · [pós:55](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java#L55) · 10 de 12 linhas localizadas no recorte.

```
   16  public class QueueScreen extends EchoScreen {
   20          super(context, layoutInflater);
   21          viewBinding.backgroundImage.setImageDrawable(new StripesBackground(context));
   25          viewBinding.largeLabel.setText(String.format(getEchoLanguage(), "%d", queueSecondsLeft / 3600));
   26          viewBinding.belowLabel.setText(context.getResources().getQuantityString(
   40              viewBinding.aboveLabel.setText(R.string.echo_queue_title_clean);
   41              viewBinding.smallLabel.setText(
   44              viewBinding.aboveLabel.setText(R.string.echo_queue_title_many);
   49              viewBinding.smallLabel.setText(context.getString(R.string.echo_queue_hours_much, timePerDay, nextYear));
   55          loadAsync(TAG, DBReader::getQueue, queue -> {
```

### 5. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java`

[pré:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L18) · [pré:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L20) · [pré:24](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L24) · [pré:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L25) · [pré:26](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L26) · [pré:27](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L27) · [pré:32](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L32) · [pré:33](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L33) · [pré:35](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L35) · [pré:36](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L36) · 10 de 16 linhas localizadas no recorte.

```
   18  public class TimeReleasePlayScreen extends EchoScreen {
   20      private final SimpleEchoScreenBinding viewBinding;
   24          super(context);
   25          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   26          viewBinding.aboveLabel.setText(R.string.echo_listened_after_title);
   27          viewBinding.backgroundImage.setImageDrawable(new RotatingSquaresBackground(context));
   32              viewBinding.largeLabel.setText(R.string.echo_listened_after_emoji_run);
   33              viewBinding.belowLabel.setText(R.string.echo_listened_after_comment_addict);
   35              viewBinding.largeLabel.setText(R.string.echo_listened_after_emoji_yoga);
   36              viewBinding.belowLabel.setText(R.string.echo_listened_after_comment_easy);
```

### 5. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java`

[pós:11](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L11) · [pós:15](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L15) · [pós:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L16) · [pós:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L17) · [pós:22](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L22) · [pós:23](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L23) · [pós:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L25) · [pós:26](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L26) · [pós:28](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L28) · [pós:36](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java#L36)

```
   11  public class TimeReleasePlayScreen extends EchoScreen {
   15          super(context, layoutInflater);
   16          viewBinding.aboveLabel.setText(R.string.echo_listened_after_title);
   17          viewBinding.backgroundImage.setImageDrawable(new RotatingSquaresBackground(context));
   22              viewBinding.largeLabel.setText(R.string.echo_listened_after_emoji_run);
   23              viewBinding.belowLabel.setText(R.string.echo_listened_after_comment_addict);
   25              viewBinding.largeLabel.setText(R.string.echo_listened_after_emoji_yoga);
   26              viewBinding.belowLabel.setText(R.string.echo_listened_after_comment_easy);
   28          viewBinding.smallLabel.setText(context.getString(R.string.echo_listened_after_time,
   36          loadAsync(TAG,
```

### 6. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java`

[pré:15](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L15) · [pré:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L16) · [pré:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L19) · [pré:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L20) · [pré:21](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L21) · [pré:22](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L22) · [pré:28](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L28) · [pré:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L29) · [pré:30](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L30) · [pré:33](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L33) · 10 de 19 linhas localizadas no recorte.

```
   15  public class HoarderScreen extends EchoScreen {
   16      private final SimpleEchoScreenBinding viewBinding;
   19          super(context);
   20          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   21          viewBinding.aboveLabel.setText(R.string.echo_hoarder_title);
   22          viewBinding.backgroundImage.setImageDrawable(new WavesBackground(context));
   28              viewBinding.largeLabel.setText(R.string.echo_hoarder_emoji_cabinet);
   29              viewBinding.belowLabel.setText(R.string.echo_hoarder_subtitle_hoarder);
   30              viewBinding.smallLabel.setText(context.getString(R.string.echo_hoarder_comment_hoarder,
   33              viewBinding.largeLabel.setText(R.string.echo_hoarder_emoji_check);
```

### 6. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java`

[pós:13](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L13) · [pós:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L16) · [pós:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L17) · [pós:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L18) · [pós:24](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L24) · [pós:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L25) · [pós:26](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L26) · [pós:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L29) · [pós:30](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L30) · [pós:31](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java#L31) · 10 de 13 linhas localizadas no recorte.

```
   13  public class HoarderScreen extends EchoScreen {
   16          super(context, layoutInflater);
   17          viewBinding.aboveLabel.setText(R.string.echo_hoarder_title);
   18          viewBinding.backgroundImage.setImageDrawable(new WavesBackground(context));
   24              viewBinding.largeLabel.setText(R.string.echo_hoarder_emoji_cabinet);
   25              viewBinding.belowLabel.setText(R.string.echo_hoarder_subtitle_hoarder);
   26              viewBinding.smallLabel.setText(context.getString(R.string.echo_hoarder_comment_hoarder,
   29              viewBinding.largeLabel.setText(R.string.echo_hoarder_emoji_check);
   30              viewBinding.belowLabel.setText(R.string.echo_hoarder_subtitle_medium);
   31              viewBinding.smallLabel.setText(context.getString(R.string.echo_hoarder_comment_medium,
```

### 7. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java`

[pré:16](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L16) · [pré:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L17) · [pré:20](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L20) · [pré:21](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L21) · [pré:22](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L22) · [pré:23](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L23) · [pré:25](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L25) · [pré:26](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L26) · [pré:30](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L30) · [pré:31](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L31) · 10 de 14 linhas localizadas no recorte.

```
   16  public class ThanksScreen extends EchoScreen {
   17      private final SimpleEchoScreenBinding viewBinding;
   20          super(context);
   21          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   22          viewBinding.aboveLabel.setText("");
   23          viewBinding.largeLabel.setText(R.string.echo_thanks_large);
   25          viewBinding.smallLabel.setText(R.string.echo_thanks_now_favorite);
   26          viewBinding.backgroundImage.setImageDrawable(new RotatingSquaresBackground(context));
   30      public View getView() {
   31          return viewBinding.getRoot();
```

### 7. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java`

[pós:14](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L14) · [pós:17](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L17) · [pós:18](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L18) · [pós:19](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L19) · [pós:21](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L21) · [pós:22](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L22) · [pós:31](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L31) · [pós:33](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java#L33)

```
   14  public class ThanksScreen extends EchoScreen {
   17          super(context, layoutInflater);
   18          viewBinding.aboveLabel.setText("");
   19          viewBinding.largeLabel.setText(R.string.echo_thanks_large);
   21          viewBinding.smallLabel.setText(R.string.echo_thanks_now_favorite);
   22          viewBinding.backgroundImage.setImageDrawable(new RotatingSquaresBackground(context));
   31              viewBinding.belowLabel.setText(context.getString(R.string.echo_thanks_we_are_glad_old, dateFrom));
   33              viewBinding.belowLabel.setText(R.string.echo_thanks_we_are_glad_new);
```

### 8. Original · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java`

[pré:34](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L34) · [pré:37](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L37) · [pré:44](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L44) · [pré:45](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L45) · [pré:46](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L46) · [pré:47](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L47) · [pré:49](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L49) · [pré:50](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L50) · [pré:52](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L52) · [pré:56](https://github.com/Emilly-Pinheiro/AntennaPod/blob/f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L56) · 10 de 16 linhas localizadas no recorte.

```
   34  public class FinalShareScreen extends EchoScreen {
   37      private final SimpleEchoScreenBinding viewBinding;
   44          super(context);
   45          viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
   46          viewBinding.actionButton.setOnClickListener(v -> share());
   47          viewBinding.actionButton.setCompoundDrawablesWithIntrinsicBounds(ResourcesCompat.getDrawable(
   49          viewBinding.actionButton.setVisibility(View.VISIBLE);
   50          viewBinding.actionButton.setText(R.string.share_label);
   52          viewBinding.backgroundImage.setImageDrawable(background);
   56      public View getView() {
```

### 8. Pós · `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java`

[pós:29](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L29) · [pós:37](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L37) · [pós:38](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L38) · [pós:39](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L39) · [pós:41](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L41) · [pós:42](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L42) · [pós:44](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L44) · [pós:53](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L53) · [pós:54](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L54) · [pós:78](https://github.com/Emilly-Pinheiro/AntennaPod/blob/b5d318611039f1c6eef07241c51710e3ad08c334/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java#L78)

```
   29  public class FinalShareScreen extends EchoScreen {
   37          super(context, layoutInflater);
   38          viewBinding.actionButton.setOnClickListener(v -> share());
   39          viewBinding.actionButton.setCompoundDrawablesWithIntrinsicBounds(ResourcesCompat.getDrawable(
   41          viewBinding.actionButton.setVisibility(View.VISIBLE);
   42          viewBinding.actionButton.setText(R.string.share_label);
   44          viewBinding.backgroundImage.setImageDrawable(background);
   53              viewBinding.backgroundImage.setImageDrawable(null);
   54              viewBinding.backgroundImage.setImageDrawable(background);
   78          loadAsync(TAG, () -> {
```

## Trechos do diff

Os cabeçalhos de arquivo e os intervalos pré e pós são os emitidos pelo Git. Os blocos mostram os hunks selecionados. O comando abaixo recupera o diff integral dos caminhos listados.

### 1. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java
index 9654ca1fc..720884f3f 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java
@@ -4,16 +4,28 @@ import android.content.Context;
 import android.content.res.Configuration;
 import android.content.res.Resources;
+import android.util.Log;
+import android.view.LayoutInflater;
 import android.view.View;
 import androidx.annotation.NonNull;
 import de.danoeh.antennapod.storage.database.DBReader;
 import de.danoeh.antennapod.ui.echo.R;
+import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;
+import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
+import io.reactivex.rxjava3.core.Observable;
+import io.reactivex.rxjava3.disposables.Disposable;
+import io.reactivex.rxjava3.functions.Consumer;
+import io.reactivex.rxjava3.schedulers.Schedulers;

 import java.util.Locale;
+import java.util.concurrent.Callable;

 public abstract class EchoScreen {
     protected final Context context;
+    protected final SimpleEchoScreenBinding viewBinding;
+    private Disposable disposable;

-    public EchoScreen(Context context) {
+    public EchoScreen(Context context, LayoutInflater layoutInflater) {
         this.context = context;
+        this.viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
     }

@@ -38,8 +50,20 @@ public abstract class EchoScreen {

     public void postInvalidate() {
-        // Do nothing by default
+        viewBinding.backgroundImage.postInvalidate();
+    }
+
+    public View getView() {
+        return viewBinding.getRoot();
     }

-    public abstract View getView();
+    protected <T> void loadAsync(String logTag, Callable<T> loader, Consumer<T> onLoaded) {
+        if (disposable != null) {
+            disposable.dispose();
+        }
+        disposable = Observable.fromCallable(loader)
+                .subscribeOn(Schedulers.computation())
+                .observeOn(AndroidSchedulers.mainThread())
+                .subscribe(onLoaded, error -> Log.e(logTag, Log.getStackTraceString(error)));
+    }

     public void startLoading(DBReader.StatisticsResult statisticsResult) {
```

### 2. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java
index b9fa5bcda..7c9ffcffa 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java
@@ -7,12 +7,9 @@ import de.danoeh.antennapod.ui.echo.EchoConfig;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.BubbleBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;

 public class IntroScreen extends EchoScreen {
-    private final SimpleEchoScreenBinding viewBinding;

     public IntroScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.echoLogo.setVisibility(View.VISIBLE);
         viewBinding.aboveLabel.setText(R.string.echo_intro_your_year);
@@ -22,13 +19,3 @@ public class IntroScreen extends EchoScreen {
         viewBinding.backgroundImage.setImageDrawable(new BubbleBackground(context));
     }
-
-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
 }
```

### 3. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java
index 367e21dea..72a7f2ee6 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java
@@ -3,17 +3,13 @@ package de.danoeh.antennapod.ui.echo.screen;
 import android.content.Context;
 import android.view.LayoutInflater;
-import android.view.View;
 import de.danoeh.antennapod.storage.database.DBReader;
 import de.danoeh.antennapod.storage.database.StatisticsItem;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.WaveformBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;

 public class HoursPlayedScreen extends EchoScreen {
-    private final SimpleEchoScreenBinding viewBinding;

     public HoursPlayedScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.aboveLabel.setText(R.string.echo_hours_this_year);
         viewBinding.backgroundImage.setImageDrawable(new WaveformBackground(context));
@@ -26,14 +22,4 @@ public class HoursPlayedScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     @Override
     public void startLoading(DBReader.StatisticsResult statisticsResult) {
```

### 4. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java
index 2b975bcdd..e885a43cd 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java
@@ -2,7 +2,5 @@ package de.danoeh.antennapod.ui.echo.screen;

 import android.content.Context;
-import android.util.Log;
 import android.view.LayoutInflater;
-import android.view.View;
 import de.danoeh.antennapod.model.feed.FeedItem;
 import de.danoeh.antennapod.storage.database.DBReader;
@@ -12,10 +10,5 @@ import de.danoeh.antennapod.ui.echo.EchoConfig;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.StripesBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;
 import de.danoeh.antennapod.ui.episodes.PlaybackSpeedUtils;
-import io.reactivex.rxjava3.core.Observable;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.disposables.Disposable;
-import io.reactivex.rxjava3.schedulers.Schedulers;

 import java.util.Calendar;
@@ -23,10 +16,7 @@ import java.util.Calendar;
 public class QueueScreen extends EchoScreen {
     private static final String TAG = "QueueScreen";
-    private final SimpleEchoScreenBinding viewBinding;
-    private Disposable disposable;

     public QueueScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.backgroundImage.setImageDrawable(new StripesBackground(context));
     }
@@ -61,37 +51,21 @@ public class QueueScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     @Override
     public void startLoading(DBReader.StatisticsResult statisticsResult) {
-        if (disposable != null) {
-            disposable.dispose();
-        }
-        disposable = Observable.fromCallable(DBReader::getQueue)
-                .subscribeOn(Schedulers.computation())
-                .observeOn(AndroidSchedulers.mainThread())
-                .subscribe(queue -> {
-                    long queueSecondsLeft = 0;
-                    for (FeedItem item : queue) {
-                        float playbackSpeed = 1;
-                        if (UserPreferences.timeRespectsSpeed()) {
-                            playbackSpeed = PlaybackSpeedUtils.getCurrentPlaybackSpeed(item.getMedia());
-                        }
-                        if (item.getMedia() != null) {
-                            long itemTimeLeft = item.getMedia().getDuration() - item.getMedia().getPosition();
-                            queueSecondsLeft += (long) (itemTimeLeft / playbackSpeed);
-                        }
-                    }
-                    queueSecondsLeft /= 1000;
-                    display(queue.size(), queueSecondsLeft);
-                }, error -> Log.e(TAG, Log.getStackTraceString(error)));
+        loadAsync(TAG, DBReader::getQueue, queue -> {
+            long queueSecondsLeft = 0;
+            for (FeedItem item : queue) {
+                float playbackSpeed = 1;
+                if (UserPreferences.timeRespectsSpeed()) {
+                    playbackSpeed = PlaybackSpeedUtils.getCurrentPlaybackSpeed(item.getMedia());
+                }
+                if (item.getMedia() != null) {
+                    long itemTimeLeft = item.getMedia().getDuration() - item.getMedia().getPosition();
+                    queueSecondsLeft += (long) (itemTimeLeft / playbackSpeed);
+                }
+            }
+            queueSecondsLeft /= 1000;
+            display(queue.size(), queueSecondsLeft);
+        });
     }
 }
```

### 5. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java
index 31bc73d21..6acf5f0f7 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java
@@ -2,7 +2,5 @@ package de.danoeh.antennapod.ui.echo.screen;

 import android.content.Context;
-import android.util.Log;
 import android.view.LayoutInflater;
-import android.view.View;
 import de.danoeh.antennapod.storage.database.DBReader;
 import de.danoeh.antennapod.ui.common.Converter;
@@ -10,18 +8,10 @@ import de.danoeh.antennapod.ui.echo.EchoConfig;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.RotatingSquaresBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;
-import io.reactivex.rxjava3.core.Observable;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.disposables.Disposable;
-import io.reactivex.rxjava3.schedulers.Schedulers;

 public class TimeReleasePlayScreen extends EchoScreen {
     private static final String TAG = "TimeReleasePlayScreen";
-    private final SimpleEchoScreenBinding viewBinding;
-    private Disposable disposable;

     public TimeReleasePlayScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.aboveLabel.setText(R.string.echo_listened_after_title);
         viewBinding.backgroundImage.setImageDrawable(new RotatingSquaresBackground(context));
@@ -41,25 +31,10 @@ public class TimeReleasePlayScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     @Override
     public void startLoading(DBReader.StatisticsResult statisticsResult) {
         super.startLoading(statisticsResult);
-        if (disposable != null) {
-            disposable.dispose();
-        }
-        disposable = Observable.fromCallable(() ->
-                        DBReader.getTimeBetweenReleaseAndPlayback(EchoConfig.jan1(), Long.MAX_VALUE))
-                .subscribeOn(Schedulers.computation())
-                .observeOn(AndroidSchedulers.mainThread())
-                .subscribe(this::display, error -> Log.e(TAG, Log.getStackTraceString(error)));
+        loadAsync(TAG,
+                () -> DBReader.getTimeBetweenReleaseAndPlayback(EchoConfig.jan1(), Long.MAX_VALUE),
+                this::display);
     }
 }
```

### 6. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java
index 4f1b7af13..85b1b0877 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java
@@ -4,19 +4,15 @@ import android.content.Context;
 import android.text.TextUtils;
 import android.view.LayoutInflater;
-import android.view.View;
 import de.danoeh.antennapod.storage.database.DBReader;
 import de.danoeh.antennapod.storage.database.StatisticsItem;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.WavesBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;

 import java.util.ArrayList;

 public class HoarderScreen extends EchoScreen {
-    private final SimpleEchoScreenBinding viewBinding;

     public HoarderScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.aboveLabel.setText(R.string.echo_hoarder_title);
         viewBinding.backgroundImage.setImageDrawable(new WavesBackground(context));
@@ -43,14 +39,4 @@ public class HoarderScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     @Override
     public void startLoading(DBReader.StatisticsResult statisticsResult) {
```

### 7. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java
index 34f4e9e7e..30e81e17d 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java
@@ -4,10 +4,8 @@ import android.content.Context;
 import android.text.format.DateFormat;
 import android.view.LayoutInflater;
-import android.view.View;
 import de.danoeh.antennapod.storage.database.DBReader;
 import de.danoeh.antennapod.ui.echo.EchoConfig;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.RotatingSquaresBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;

 import java.text.SimpleDateFormat;
@@ -15,9 +13,7 @@ import java.util.Date;

 public class ThanksScreen extends EchoScreen {
-    private final SimpleEchoScreenBinding viewBinding;

     public ThanksScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.aboveLabel.setText("");
         viewBinding.largeLabel.setText(R.string.echo_thanks_large);
@@ -27,14 +23,4 @@ public class ThanksScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     @Override
     public void startLoading(DBReader.StatisticsResult statisticsResult) {
```

### 8. `ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java`

```diff
diff --git a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java
index 0ce8fdac1..b269954bf 100644
--- a/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java
+++ b/ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java
@@ -21,9 +21,4 @@ import de.danoeh.antennapod.ui.echo.EchoConfig;
 import de.danoeh.antennapod.ui.echo.R;
 import de.danoeh.antennapod.ui.echo.background.FinalShareBackground;
-import de.danoeh.antennapod.ui.echo.databinding.SimpleEchoScreenBinding;
-import io.reactivex.rxjava3.core.Observable;
-import io.reactivex.rxjava3.android.schedulers.AndroidSchedulers;
-import io.reactivex.rxjava3.disposables.Disposable;
-import io.reactivex.rxjava3.schedulers.Schedulers;

 import java.io.File;
@@ -35,13 +30,10 @@ public class FinalShareScreen extends EchoScreen {
     private static final int SHARE_SIZE = 1000;
     private static final String TAG = "FinalShareScreen";
-    private final SimpleEchoScreenBinding viewBinding;
     private final ArrayList<String> favoritePodNames = new ArrayList<>();
     private final ArrayList<Drawable> favoritePodImages = new ArrayList<>();
     private final FinalShareBackground background;
-    private Disposable disposable;

     public FinalShareScreen(Context context, LayoutInflater layoutInflater) {
-        super(context);
-        viewBinding = SimpleEchoScreenBinding.inflate(layoutInflater);
+        super(context, layoutInflater);
         viewBinding.actionButton.setOnClickListener(v -> share());
         viewBinding.actionButton.setCompoundDrawablesWithIntrinsicBounds(ResourcesCompat.getDrawable(
@@ -53,14 +45,4 @@ public class FinalShareScreen extends EchoScreen {
     }

-    @Override
-    public View getView() {
-        return viewBinding.getRoot();
-    }
-
-    @Override
-    public void postInvalidate() {
-        viewBinding.backgroundImage.postInvalidate();
-    }
-
     private void share() {
         try {
@@ -94,34 +76,26 @@ public class FinalShareScreen extends EchoScreen {
             favoritePodNames.add(statisticsData.feedTime.get(i).feed.getTitle());
         }
-        if (disposable != null) {
-            disposable.dispose();
-        }
-        disposable = Observable.fromCallable(
-                () -> {
-                    favoritePodImages.clear();
-                    for (int i = 0; i < 5 && i < statisticsData.feedTime.size(); i++) {
-                        BitmapDrawable cover = new BitmapDrawable(context.getResources(), (Bitmap) null);
-                        try {
-                            final int size = SHARE_SIZE / 3;
-                            final int radius = (i == 0) ? (size / 16) : (size / 8);
-                            cover = new BitmapDrawable(context.getResources(), Glide.with(context)
-                                    .asBitmap()
-                                    .load(statisticsData.feedTime.get(i).feed.getImageUrl())
-                                    .apply(new RequestOptions()
-                                            .fitCenter()
-                                            .transform(new RoundedCorners(radius)))
-                                    .submit(size, size)
-                                    .get(5, TimeUnit.SECONDS));
-                        } catch (Exception e) {
-                            Log.d(TAG, "Loading cover: " + e.getMessage());
-                        }
-                        favoritePodImages.add(cover);
-                    }
-                    return statisticsData;
-                })
-        .subscribeOn(Schedulers.computation())
-        .observeOn(AndroidSchedulers.mainThread())
-        .subscribe(result -> { },
-                error -> Log.e(TAG, Log.getStackTraceString(error)));
+        loadAsync(TAG, () -> {
+            favoritePodImages.clear();
+            for (int i = 0; i < 5 && i < statisticsData.feedTime.size(); i++) {
+                BitmapDrawable cover = new BitmapDrawable(context.getResources(), (Bitmap) null);
+                try {
+                    final int size = SHARE_SIZE / 3;
+                    final int radius = (i == 0) ? (size / 16) : (size / 8);
+                    cover = new BitmapDrawable(context.getResources(), Glide.with(context)
+                            .asBitmap()
+                            .load(statisticsData.feedTime.get(i).feed.getImageUrl())
+                            .apply(new RequestOptions()
+                                    .fitCenter()
+                                    .transform(new RoundedCorners(radius)))
+                            .submit(size, size)
+                            .get(5, TimeUnit.SECONDS));
+                } catch (Exception e) {
+                    Log.d(TAG, "Loading cover: " + e.getMessage());
+                }
+                favoritePodImages.add(cover);
+            }
+            return statisticsData;
+        }, result -> { });
     }
 }
```

## Limites de consulta

Os objetos Git e os arquivos do recorte estavam acessíveis localmente. A consulta remota depende da disponibilidade do fork.

## Consulta integral

Execute no ambiente indicado acima. Substitua o caminho do primeiro comando por qualquer linha da tabela de arquivos.

```text
git -C "ferramentas/rq3-antennapod-gemini.git" show "f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc:ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java"
git -C "ferramentas/rq3-antennapod-gemini.git" show "b5d318611039f1c6eef07241c51710e3ad08c334:ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java"
git -C "ferramentas/rq3-antennapod-gemini.git" diff --no-ext-diff f196548ce87fa92f7ab9ffaa3692e9ab5f70acfc b5d318611039f1c6eef07241c51710e3ad08c334 -- "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/EchoScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/IntroScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoursPlayedScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/QueueScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/TimeReleasePlayScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/HoarderScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/ThanksScreen.java" "ui/echo/src/main/java/de/danoeh/antennapod/ui/echo/screen/FinalShareScreen.java"
```

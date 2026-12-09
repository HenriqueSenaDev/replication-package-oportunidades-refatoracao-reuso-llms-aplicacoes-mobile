# Evidências técnicas do piloto de RQ1 e RQ2

Material comum aos dois avaliadores, organizado pelos 12 casos da lista do piloto. Os documentos identificam as revisões, os arquivos e os pontos de uso localizados. A sequência segue a lista de casos.

| Modelo | Aplicativo | Intervenção | Documento |
|---|---|---|---|
| Claude Opus 5.5 | AntennaPod | R2 | [Busca HTTP/JSON de podcasts](claude-antennapod-r02.md) |
| Claude Opus 5.5 | SeriesGuide | R6 | [Datas relativas em consultas TMDB](claude-seriesguide-r06.md) |
| Claude Opus 5.5 | Nextcloud Android | R2 | [Notificações de foreground de upload](claude-nextcloud-r02.md) |
| Claude Opus 5.5 | Signal Android | R3 | [Endereços e intents da Play Store](claude-signal-r03.md) |
| GPT-6.1 Sol Extra High | AntennaPod | R5 | [Serialização de payloads de sincronização](gpt-antennapod-r05.md) |
| GPT-6.1 Sol Extra High | SeriesGuide | R3 | [Transições de estado em resultados de busca](gpt-seriesguide-r03.md) |
| GPT-6.1 Sol Extra High | Nextcloud Android | R3 | [Tematização de botões de diálogos](gpt-nextcloud-r03.md) |
| GPT-6.1 Sol Extra High | Signal Android | R4 | [Leitura escalar de cursores](gpt-signal-r04.md) |
| Gemini 4 Neon High | AntennaPod | R13 | [Binding, invalidação e carga em telas Echo](gemini-antennapod-r13.md) |
| Gemini 4 Neon High | SeriesGuide | R1 | [Paginação e envio em lotes da Hexagon](gemini-seriesguide-r01.md) |
| Gemini 4 Neon High | Nextcloud Android | R4 | [Polling de tarefas e de mensagens](gemini-nextcloud-r04.md) |
| Gemini 4 Neon High | Signal Android | R3 | [Introspecção de esquema SQLite em migrações](gemini-signal-r03.md) |

## Como consultar

1. Abra o documento correspondente à chave da sua ficha. Confira os dois SHAs e o caminho no repositório.
2. Examine as linhas da revisão original e depois os hunks e as linhas pós. Use as âncoras ou os comandos Git do documento para recuperar o arquivo completo e verificar os usos.
3. Use o protocolo para registrar a interpretação na sua própria ficha. Os recortes são evidência de código versionado. Evidência de execução ou de compilação requer documentação própria vinculada ao SHA e ao escopo.

[Protocolo de avaliação](../../protocolo-avaliacao.md) · [Lista de casos](../casos-piloto.csv)

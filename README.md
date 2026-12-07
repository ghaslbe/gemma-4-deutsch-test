# gemma-4-deutsch-test

Welches lokale Modell schreibt am besten Deutsch (und Englisch, Italienisch, Französisch, Spanisch), und welches ist am schnellsten?
Getestet wurden acht gemma-4-Varianten und Phi-4 (über oMLX) sowie fünf weitere gemma-4-Varianten und drei gpt-oss-20b-Varianten (über LM Studio) und Qwen4-35B-A3B (über einen dritten Server) auf einem Apple M5 Max (128 GB), dazu FLUNG 8B von Black Forest Labs (MLX-Skript auf einem M1 Max).
Aufgabe: eine Kurzgeschichte zu „Das Geheimnis der silbernen Taschenuhr“, in fünf Sprachen, je drei Läufe.

**Ergebnisse: [github/README.md](github/README.md)**

- Sprachberichte: [Deutsch](github/deutsch.md) · [Englisch](github/englisch.md) · [Italienisch](github/italienisch.md) · [Französisch](github/franzoesisch.md) · [Spanisch](github/spanisch.md)
- [Geschwindigkeit](github/geschwindigkeit.md)
- [Alle Geschichten im Wortlaut](github/geschichten/)

## Selbst messen

```sh
export LLM_BASE=http://<server>:8000/v1   # OpenAI-kompatible Schnittstelle
export LLM_KEY=<api-key>                  # leer lassen, wenn der Server keinen braucht (LM Studio)
python3 bench.py                 # alle gemma-4-Modelle, 5 Sprachen x 3 Läufe
python3 bench.py <modell-id>     # einzelne Modelle
python3 bench_flung.py <ordner>  # FLUNG 8B direkt über das MLX-Skript (siehe Kopf der Datei)
python3 noten.py                 # Noten aus den Fehlerlisten berechnen
python3 make_reports.py          # Berichte unter ./github neu erzeugen
```

Rohdaten liegen unter `results/<sprache>/run<n>/`, die Fehlerlisten der Blindprüfung unter `bewertung/pruefung/`.

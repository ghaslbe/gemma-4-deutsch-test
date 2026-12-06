# gemma-4-deutsch-test

Welches lokale gemma-4-Modell schreibt am besten (Deutsch, Englisch, Italienisch, Französisch, Spanisch), und welches ist am schnellsten?
Getestet auf einem Apple M5 Max (128 GB) mit oMLX; Aufgabe: eine Kurzgeschichte zu
„Das Geheimnis der silbernen Taschenuhr“.

**Ergebnisse: [github/README.md](github/README.md)**

- [Deutsch-Qualität](github/deutsch-qualitaet.md)
- [Geschwindigkeit](github/geschwindigkeit.md)
- [Alle Geschichten im Wortlaut](github/geschichten/)

## Selbst messen

```sh
export LLM_BASE=http://<server>:8000/v1   # OpenAI-kompatible Schnittstelle
export LLM_KEY=<api-key>
python3 bench.py                 # alle gemma-4-Modelle, 5 Sprachen x 3 Läufe
python3 bench.py <modell-id>     # einzelne Modelle
python3 make_reports.py          # Berichte unter ./github neu erzeugen
```

Rohdaten liegen unter `results/<sprache>/run<n>/`, die Fehlerlisten der Blindprüfung unter `bewertung/pruefung/`; `noten.py` rechnet sie in Noten um.

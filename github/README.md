# Lokale Modelle im Sprachtest: „Das Geheimnis der silbernen Taschenuhr“

> **Zwischenstand** – der Test läuft noch: 15 Modelle (gemma-4, gpt-oss, Phi-4) in fünf Sprachen mit je drei Läufen. Die Tabelle zeigt nur Modelle, die schon gemessen sind. Bewertet ist bisher nur Deutsch, und nur der erste der drei Läufe; die übrigen Noten und die Rangfolge folgen.

Die Geschwindigkeit ist neu gemessen: Im ersten Anlauf war der Rechner zeitweise gebremst, diese Zahlen sind verworfen. Jetzt prüft eine Referenzmessung vor und nach jedem Modell, dass der Rechner mit voller Leistung läuft.

## Gesamtübersicht

Noten von 1 (sehr gut) bis 6 (ungenügend), nur für die Sprache. Geschwindigkeit als Median über alle Läufe.

| Modell (Hugging Face) | Größe | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Ø Note | Wörter/s | Token/s | Zeit je Geschichte |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|---:|---:|
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 3,0 | – | – | – | – | **–** | 86,7 | 138,9 | 5,8 s |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 3,3 | – | – | – | – | **–** | 86,6 | 138,6 | 6,5 s |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 3,3 | – | – | – | – | **–** | 84,9 | 135,5 | 6,2 s |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 2,0 | – | – | – | – | **–** | 81,9 | 131,1 | 6,7 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 2,0 | – | – | – | – | **–** | 81,9 | 131,9 | 6,7 s |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 3,0 | – | – | – | – | **–** | 60,1 | 97,4 | 9,1 s |

## Nicht gewertet

- [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) (14,51 GB): Basismodell ohne Instruktions-Training („-it“ fehlt im Namen). Es lieferte in beiden deutschen Läufen nur Wortsalat und wurde in den übrigen Sprachen nicht weiter getestet.

## Berichte

- [Deutsch](deutsch.md): Noten und gefundene Fehler je Modell
- [Englisch](englisch.md): Noten und gefundene Fehler je Modell
- [Italienisch](italienisch.md): Noten und gefundene Fehler je Modell
- [Französisch](franzoesisch.md): Noten und gefundene Fehler je Modell
- [Spanisch](spanisch.md): Noten und gefundene Fehler je Modell
- [Geschwindigkeit](geschwindigkeit.md): Token/s, Wörter/s, Zeit je Geschichte, Denk-Token
- [Geschichten](geschichten/): alle erzeugten Texte im Wortlaut, nach Sprache

## Testaufbau

- Rechner: Apple M5 Max mit 128 GB, Server-Software oMLX (OpenAI-kompatible Schnittstelle)
- Aufgabe: eine Kurzgeschichte von 500 bis 600 Wörtern mit dem Titel „Das Geheimnis der silbernen Taschenuhr“; Auftrag und Titel jeweils in der Zielsprache (Wortlaut in `bench.py`)
- Fünf Sprachen, je drei Läufe pro Modell mit den Seeds 42, 43 und 44
- Temperatur 0,7; kein System-Prompt; Streaming; höchstens 4000 Token je Antwort
- Vor der Messung wird das Modell geladen, die Ladezeit zählt nicht zur Zeit je Geschichte
- Bremsschutz: Vor und nach jedem Modell wird ein Referenzmodell gemessen (ungebremst rund 140 Token/s). Liegt es unter 120 Token/s, wird gewartet und wiederholt
- Skripte: `bench.py` (Messung), `make_reports.py` (Berichte); Rohdaten unter `results/<sprache>/run<n>/`

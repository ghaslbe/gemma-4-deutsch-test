# Lokale Modelle im Sprachtest: „Das Geheimnis der silbernen Taschenuhr“

> **Zwischenstand** – der Test läuft noch: fünf Sprachen (Deutsch, Englisch, Italienisch, Französisch, Spanisch) mit je drei Läufen pro Modell. Bisher ist nur Deutsch bewertet, und zwar auf Basis des ersten Laufs. Noten und Rangfolge ändern sich noch.

## Gesamtübersicht

Noten von 1 (sehr gut) bis 6 (ungenügend), nur für die Sprache. Geschwindigkeit als Median über alle Läufe.

| Modell (Hugging Face) | Größe | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Ø Note | Wörter/s | Token/s | Zeit je Geschichte |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|---:|---:|
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 3,3 | – | – | – | – | **–** | 49,5 | 79,9 | 11,6 s |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 3,0 | – | – | – | – | **–** | 49,5 | 79,7 | 11,4 s |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 2,0 | – | – | – | – | **–** | 48,9 | 80,7 | 11,2 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 2,0 | – | – | – | – | **–** | 48,2 | 79,2 | 11,4 s |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 3,3 | – | – | – | – | **–** | 39,9 | 64,3 | 13,9 s |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 3,0 | – | – | – | – | **–** | 39,2 | 64,4 | 14,4 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 15,44 GB | 2,3 | – | – | – | – | **–** | 12,8 | 73,0 | 41,8 s |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 33,02 GB | 1,7 | – | – | – | – | **–** | 6,6 | 10,5 | 83,6 s |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 27,39 GB | 2,7 | – | – | – | – | **–** | 3,7 | 11,9 | 131,0 s |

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
- Vor der Messung wird das Modell mit einer Mini-Anfrage geladen, die Ladezeit zählt nicht zur Zeit je Geschichte
- Skripte: `bench.py` (Messung), `make_reports.py` (Berichte); Rohdaten unter `results/<sprache>/run<n>/`

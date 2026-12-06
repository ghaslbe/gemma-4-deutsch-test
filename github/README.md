# Lokale Modelle im Sprachtest: „Das Geheimnis der silbernen Taschenuhr“

> **Zwischenstand** – der Test läuft noch: 15 Modelle (gemma-4, gpt-oss, Phi-4) in fünf Sprachen mit je drei Läufen. Benotet sind bisher sechs gemma-4-Modelle (26B-A4B-Varianten). Phi-4, gpt-oss, das nachdenkende 26B-Modell und die beiden 31B-Modelle folgen; Modelle ohne Noten in der Tabelle sind gemessen, aber noch nicht geprüft.

- **Tempo:** Die 4-Bit-Varianten des 26B-A4B liegen mit 131 bis 139 Token/s praktisch gleichauf, eine Geschichte dauert rund 6 Sekunden. Die 8-Bit-Variante kommt auf 97 Token/s.
- **Sprache:** Deutsch ist für alle sechs die schwächste der fünf Sprachen (Noten 1,8 bis 2,8), Englisch die stärkste (1,2 bis 2,0). Die Unterschiede zwischen den Varianten sind klein und liegen bei drei Texten je Sprache im Bereich des Zufalls.
- **8 Bit lohnt sich hier nicht eindeutig:** Die doppelt so große 8-Bit-Variante schreibt nicht erkennbar besser als die 4-Bit-Varianten, ist aber langsamer.

## Gesamtübersicht

Noten von 1 (sehr gut) bis 6 (ungenügend), nur für die Sprache. Geschwindigkeit als Median über alle Läufe.

| Modell (Hugging Face) | Größe | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Ø Note | Wörter/s | Token/s | Zeit je Geschichte |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|---:|---:|
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 2,5 | 1,2 | 1,3 | 1,7 | 1,3 | **1,60** | 60,3 | 97,2 | 8,8 s |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 2,3 | 1,3 | 1,8 | 1,7 | 1,3 | **1,68** | 81,9 | 131,1 | 6,7 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 2,3 | 1,3 | 1,8 | 1,7 | 1,3 | **1,68** | 81,9 | 131,9 | 6,7 s |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 1,8 | 1,7 | 2,0 | 1,3 | 1,7 | **1,70** | 86,7 | 138,9 | 5,8 s |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 2,8 | 1,2 | 1,7 | 1,8 | 1,3 | **1,76** | 86,6 | 138,6 | 6,5 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 15,44 GB | 2,0 | 2,8 | 1,3 | 1,5 | 1,2 | **1,76** | 25,0 | 121,9 | 21,2 s |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 2,3 | 2,0 | 1,8 | 2,3 | 2,3 | **2,14** | 84,9 | 135,5 | 6,2 s |
| [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 8,06 GB | 2,3 | 1,2 | 1,7 | 4,8 | 2,8 | **2,56** | 7,6 | 58,0 | 69,1 s |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 33,02 GB | – | – | – | – | – | **–** | 9,2 | 14,9 | 55,1 s |

## Nicht gewertet

- [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) (14,51 GB): Basismodell ohne Instruktions-Training („-it“ fehlt im Namen). Es lieferte in beiden deutschen Läufen nur Wortsalat und wurde in den übrigen Sprachen nicht weiter getestet.
- DavidAU/OpenAI-20B-MAO-uncensored-NEO-Q5_1 (14,82 GB): liegt als GGUF-Datei vor; oMLX führt nur MLX-Modelle aus und hat das Laden abgelehnt. Nicht getestet.
- [lmstudio-community/gpt-oss-120b-MXFP4](https://huggingface.co/lmstudio-community/gpt-oss-120b-GGUF) (59,03 GB): liegt als GGUF-Datei vor; oMLX führt nur MLX-Modelle aus und hat das Laden abgelehnt. Nicht getestet.
- [lmstudio-community/gpt-oss-20b-MXFP4](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) (11,28 GB): liegt als GGUF-Datei vor; oMLX führt nur MLX-Modelle aus und hat das Laden abgelehnt. Nicht getestet.
- [unsloth/gpt-oss-20b-Q4_K_S](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) (10,82 GB): liegt als GGUF-Datei vor; oMLX führt nur MLX-Modelle aus und hat das Laden abgelehnt. Nicht getestet.
- [lmstudio-community/phi-4-Q4_K_M](https://huggingface.co/lmstudio-community/phi-4-GGUF) (8,43 GB): liegt als GGUF-Datei vor; oMLX führt nur MLX-Modelle aus und hat das Laden abgelehnt. Nicht getestet.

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

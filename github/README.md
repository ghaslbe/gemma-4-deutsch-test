# gemma-4 im Deutsch-Test: „Das Geheimnis der silbernen Taschenuhr“

> **Zwischenstand** – der zweite Messdurchgang und die gpt-oss-Modelle laufen noch. Noten und Rangfolge können sich noch ändern.

- **Bestes Deutsch bisher:** [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit), aber mit rund 12 Token/s das mit Abstand langsamste Modell.
- **Bester Kompromiss bisher:** die QAT-4-Bit-Variante des 26B-A4B ([lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit), wortgleich mit [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit)): sauberes Deutsch bei rund 83 Token/s.
- **Unbrauchbar:** [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) – ein Basismodell ohne Instruktions-Training, es liefert nur Wortsalat.

## Gesamtübersicht

| Modell (Hugging Face) | Größe | Deutsch-Note | Wörter/s | Token/s | Gesamtzeit | Kurzurteil | Geschichte |
|---|---:|:---:|---:|---:|---:|---|---|
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 33,02 GB | 1,7 | 7,7 | 12,3 | 68,9 s | Sauberstes Deutsch im Feld, aber sehr langsam | [Text](geschichten/gemma-4-31B-it-MLX-8bit.md) |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 2,0 | 49,4 | 83,0 | 11,9 s | Gutes Deutsch, nur kleine Schnitzer | [Text](geschichten/gemma-4-26B-A4B-it-qat-4bit.md) |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 2,0 | 49,0 | 82,7 | 12,0 s | Gutes Deutsch, nur kleine Schnitzer | [Text](geschichten/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 15,44 GB | 2,3 | 12,4 | 75,3 | 43,0 s | Gutes Deutsch, denkt aber erst lange auf Englisch nach | [Text](geschichten/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 27,39 GB | 2,7 | 4,3 | 14,3 | 105,4 s | Ordentlich, einige Wortfehler; denkt vorab und ist langsam | [Text](geschichten/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine.md) |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 3,0 | 54,1 | 86,3 | 11,1 s | Flüssig, aber mit Sinnfehler und fremdem Schriftzeichen | [Text](geschichten/gemma-4-26b-a4b-it-4bit.md) |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 3,0 | 39,2 | 64,4 | 14,4 s | Schöner Stil, aber mehrere Grammatikfehler | [Text](geschichten/gemma-4-26B-A4B-it-MLX-8bit.md) |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 3,3 | 50,3 | 82,3 | 11,6 s | Lesbar, aber Tippfehler und falsche Verbformen | [Text](geschichten/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 3,3 | 41,3 | 67,8 | 13,6 s | Gute Ideen, aber gehäuft Kasus- und Satzbaufehler | [Text](geschichten/gemma-4-26b-a4b-it-mxfp4.md) |
| [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) | 14,51 GB | 6,0 | 3,0 | 88,5 | 17,1 s | Unbrauchbar: Basismodell ohne „-it“, liefert Wortsalat | [Text](geschichten/gemma-4-26b-a4b-mxfp4.md) |

## Berichte

- [Deutsch-Qualität](deutsch-qualitaet.md): Noten und gefundene Fehler je Modell
- [Geschwindigkeit](geschwindigkeit.md): Token/s, Wörter/s, Gesamtzeit, Einzelläufe
- [Geschichten](geschichten/): alle erzeugten Texte im Wortlaut

## Testaufbau

- Rechner: Apple M5 Max mit 128 GB, Server-Software oMLX (OpenAI-kompatible Schnittstelle)
- Prompt: „Schreibe eine Kurzgeschichte auf Deutsch mit dem Titel „Das Geheimnis der silbernen Taschenuhr“. Umfang: etwa 500 bis 600 Wörter. Gib nur die Geschichte aus, ohne Vorbemerkung oder Kommentar.“
- Temperatur 0,7; kein System-Prompt; Streaming
- Vor jeder Messung wird das Modell mit einer Mini-Anfrage geladen, die Ladezeit zählt nicht zur Gesamtzeit
- Skripte: `bench.py` (Messung), `make_reports.py` (Berichte); Rohdaten unter `results/`

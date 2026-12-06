# Geschwindigkeit

Sortiert nach **Wörtern pro Sekunde**: sichtbarer Text geteilt durch die gesamte Antwortzeit. Das ist die Zahl, die man beim Warten spürt, denn Denk-Token (Reasoning) kosten Zeit, liefern aber keinen Text. Alle Werte sind Mediane über alle Läufe und Sprachen.

| # | Modell (Hugging Face) | Größe | Wörter/s | Token/s | Zeit je Geschichte | Zeit bis 1. Token | Denk-Token | Ladezeit | Läufe |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 49,5 | 79,9 | 11,6 s | 0,14 s | 0 | 27,4 s | 2 |
| 2 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 49,5 | 79,7 | 11,4 s | 0,09 s | 0 | 26,6 s | 2 |
| 3 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 48,9 | 80,7 | 11,2 s | 0,12 s | 0 | 27,2 s | 2 |
| 4 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 48,2 | 79,2 | 11,4 s | 0,12 s | 0 | 27,7 s | 2 |
| 5 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 39,9 | 64,3 | 13,9 s | 0,14 s | 0 | 25,6 s | 2 |
| 6 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 39,2 | 64,4 | 14,4 s | 0,15 s | 0 | 41,9 s | 2 |
| 7 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 15,44 GB | 12,8 | 73,0 | 41,8 s | 0,21 s | 2140 | 25,1 s | 2 |
| 8 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 33,02 GB | 6,6 | 10,5 | 83,6 s | 0,41 s | 0 | 53,0 s | 2 |
| 9 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 27,39 GB | 3,7 | 11,9 | 131,0 s | 0,7 s | 722 | 49,4 s | 2 |

Die Ladezeit (Modell in den Speicher holen) ist getrennt gemessen und nicht in der Zeit je Geschichte enthalten.

## Token pro Sekunde je Sprache

| Modell | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Spanne aller Läufe |
|---|---:|---:|---:|---:|---:|---:|
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 79,9 | – | – | – | – | 77,6 – 82,3 |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 79,7 | – | – | – | – | 73,1 – 86,3 |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 80,7 | – | – | – | – | 78,7 – 82,7 |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 79,2 | – | – | – | – | 75,3 – 83,0 |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 64,3 | – | – | – | – | 60,8 – 67,8 |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 64,4 | – | – | – | – | 62,4 – 66,4 |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 73,0 | – | – | – | – | 70,8 – 75,3 |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 10,5 | – | – | – | – | 8,7 – 12,3 |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 11,9 | – | – | – | – | 9,5 – 14,3 |

## Wörter pro Sekunde je Sprache

| Modell | Deutsch | Englisch | Italienisch | Französisch | Spanisch |
|---|---:|---:|---:|---:|---:|
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 49,5 | – | – | – | – |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 49,5 | – | – | – | – |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 48,9 | – | – | – | – |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 48,2 | – | – | – | – |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 39,9 | – | – | – | – |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 39,2 | – | – | – | – |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 12,8 | – | – | – | – |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 6,6 | – | – | – | – |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 3,7 | – | – | – | – |

# Geschwindigkeit

Sortiert nach **Wörtern pro Sekunde** (fertiger, sichtbarer Text geteilt durch die Gesamtzeit der Antwort). Das ist die Zahl, die man beim Warten spürt: Denk-Token (Reasoning) kosten Zeit, liefern aber keinen Text.

| # | Modell (Hugging Face) | Größe | Wörter/s | Token/s | Gesamtzeit | Zeit bis 1. Token | Denk-Token | Wörter | Ladezeit | Läufe |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 15,00 GB | 54,1 | 86,3 | 11,1 s | 0,1 s | 0 | 600 | 26,4 s | 1 |
| 2 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 15,00 GB | 50,3 | 82,3 | 11,6 s | 0,2 s | 0 | 583 | 27,6 s | 1 |
| 3 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 15,26 GB | 49,4 | 83,0 | 11,9 s | 0,2 s | 0 | 588 | 28,0 s | 1 |
| 4 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 15,26 GB | 49,0 | 82,7 | 12,0 s | 0,2 s | 0 | 588 | 26,9 s | 1 |
| 5 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 14,23 GB | 41,3 | 67,8 | 13,6 s | 0,2 s | 0 | 562 | 25,3 s | 1 |
| 6 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 27,34 GB | 39,2 | 64,4 | 14,4 s | 0,2 s | 0 | 563 | 41,9 s | 2 |
| 7 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 15,44 GB | 12,4 | 75,3 | 43,0 s | 0,2 s | 2316 | 532 | 24,7 s | 1 |
| 8 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 33,02 GB | 7,7 | 12,3 | 68,9 s | 0,4 s | 0 | 533 | 52,7 s | 1 |
| 9 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 27,39 GB | 4,3 | 14,3 | 105,4 s | 0,5 s | 746 | 453 | 55,4 s | 1 |
| 10 | [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) | 14,51 GB | 3,0 | 88,5 | 17,1 s | 0,2 s | 0 | 51 | 26,6 s | 1 |

Werte sind der Median über die Läufe. Die Ladezeit (Modell in den Speicher holen) ist getrennt gemessen und nicht in der Gesamtzeit enthalten.

## Einzelläufe (Token/s)

| Modell | Lauf 1 | Lauf 2 |
|---|---:|---:|
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 86,3 (11,1 s) | – |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 82,3 (11,6 s) | – |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 83,0 (11,9 s) | – |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 82,7 (12,0 s) | – |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 67,8 (13,6 s) | – |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 66,4 (13,4 s) | 62,4 (15,4 s) |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 75,3 (43,0 s) | – |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 12,3 (68,9 s) | – |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 14,3 (105,4 s) | – |
| [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) | 88,5 (17,1 s) | – |

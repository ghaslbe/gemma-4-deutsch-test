# Geschwindigkeit

Sortiert nach **Wörtern pro Sekunde**: sichtbarer Text geteilt durch die gesamte Antwortzeit. Das ist die Zahl, die man beim Warten spürt, denn Denk-Token (Reasoning) kosten Zeit, liefern aber keinen Text. Alle Werte sind Mediane über alle Läufe und Sprachen.

| # | Modell (Hugging Face) | Server | Größe | Wörter/s | Token/s | Zeit je Geschichte | Zeit bis 1. Token | Denk-Token | Ladezeit | Läufe |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | oMLX | 15,00 GB | 86,7 | 138,9 | 5,8 s | 0,05 s | 0 | – | 15 |
| 2 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | oMLX | 15,00 GB | 86,6 | 138,6 | 6,5 s | 0,05 s | 0 | – | 15 |
| 3 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | oMLX | 14,23 GB | 84,9 | 135,5 | 6,2 s | 0,06 s | 0 | 24,6 s | 15 |
| 4 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | oMLX | 15,26 GB | 81,9 | 131,1 | 6,7 s | 0,06 s | 0 | – | 15 |
| 5 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | oMLX | 15,26 GB | 81,9 | 131,9 | 6,7 s | 0,06 s | 0 | – | 15 |
| 6 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | LM Studio | 10,82 GB | 60,9 | 147,7 | 10,0 s | 2,33 s | 309 | 5,7 s | 15 |
| 7 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | oMLX | 27,34 GB | 60,3 | 97,2 | 8,8 s | 0,07 s | 0 | 42,0 s | 15 |
| 8 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | LM Studio | 11,28 GB | 57,2 | 112,0 | 10,9 s | 0,09 s | 231 | 6,2 s | 15 |
| 9 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | LM Studio | 14,82 GB | 37,4 | 103,5 | 15,2 s | 0,11 s | 709 | – | 15 |
| 10 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | LM Studio | 16,76 GB | 31,6 | 117,6 | 17,2 s | 0,14 s | 1136 | 5,7 s | 15 |
| 11 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | Splash | 59,90 GB | 30,6 | 78,4 | 19,0 s | 0,04 s | 640 | – | 15 |
| 12 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | oMLX | 15,44 GB | 25,0 | 121,9 | 21,2 s | 0,18 s | 1780 | 24,2 s | 15 |
| 13 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | LM Studio | 22,28 GB | 13,1 | 22,3 | 38,8 s | 7,08 s | 0 | 7,0 s | 15 |
| 14 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | LM Studio | 26,12 GB | 12,3 | 19,9 | 41,2 s | 0,26 s | 0 | 41,9 s | 15 |
| 15 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | LM Studio | 26,12 GB | 11,7 | 19,9 | 44,9 s | 7,31 s | 0 | 43,0 s | 15 |
| 16 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | oMLX | 33,02 GB | 9,4 | 14,9 | 53,8 s | 0,29 s | 0 | 49,8 s | 15 |
| 17 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | oMLX | 8,06 GB | 7,6 | 58,0 | 69,1 s | 0,33 s | 2967 | 11,9 s | 15 |
| 18 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | LM Studio | 27,39 GB | 4,9 | 15,3 | 102,2 s | 1,15 s | 259 | – | 15 |
| 19 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | MLX-Skript (M1 Max) | 9,61 GB | 3,2 | 5,4 | 88,4 s | 88,39 s | 0 | 3,0 s | 15 |

Die Ladezeit (Modell in den Speicher holen) ist getrennt gemessen und nicht in der Zeit je Geschichte enthalten. Ein Strich bedeutet: Das Modell lag bei der Messung schon im Speicher.

## Token pro Sekunde je Sprache

| Modell | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Spanne aller Läufe |
|---|---:|---:|---:|---:|---:|---:|
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 135,0 | 135,9 | 139,0 | 139,3 | 140,0 | 124,9 – 140,1 |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 138,6 | 139,6 | 138,6 | 138,3 | 138,5 | 137,4 – 139,9 |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 135,5 | 136,0 | 135,1 | 135,3 | 135,6 | 134,8 – 136,4 |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 130,8 | 132,1 | 129,8 | 130,9 | 131,3 | 129,5 – 132,3 |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 131,3 | 132,8 | 130,7 | 131,7 | 132,3 | 130,2 – 133,0 |
| [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 147,7 | 148,0 | 147,4 | 146,3 | 147,9 | 145,6 – 148,4 |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 97,2 | 97,7 | 96,9 | 97,2 | 97,2 | 94,1 – 97,8 |
| [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 109,6 | 114,9 | 106,2 | 109,0 | 112,0 | 105,0 – 140,1 |
| DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 104,3 | 104,2 | 102,1 | 101,3 | 104,8 | 97,7 – 122,8 |
| [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 117,0 | 117,7 | 117,6 | 117,8 | 117,3 | 116,8 – 118,0 |
| [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 69,6 | 83,7 | 72,2 | 83,8 | 81,4 | 69,3 – 85,8 |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 121,4 | 121,1 | 121,8 | 122,1 | 122,0 | 118,8 – 122,6 |
| [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 22,3 | 22,4 | 22,3 | 22,4 | 22,4 | 22,3 – 22,4 |
| [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 19,9 | 20,0 | 19,9 | 19,9 | 20,0 | 19,9 – 20,0 |
| [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 19,9 | 19,9 | 19,9 | 19,9 | 19,9 | 19,9 – 20,0 |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 14,9 | 14,9 | 14,9 | 14,9 | 14,9 | 14,8 – 15,0 |
| [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 58,2 | 58,4 | 58,1 | 57,5 | 57,5 | 57,5 – 59,0 |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 15,3 | 15,4 | 15,3 | 15,3 | 15,3 | 15,1 – 15,7 |
| [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 5,5 | 5,9 | 5,4 | 5,2 | 5,6 | 3,6 – 6,1 |

## Wörter pro Sekunde je Sprache

| Modell | Deutsch | Englisch | Italienisch | Französisch | Spanisch |
|---|---:|---:|---:|---:|---:|
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 84,0 | 106,0 | 80,6 | 86,7 | 100,5 |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 86,6 | 110,8 | 82,6 | 85,2 | 95,9 |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 84,6 | 106,2 | 76,8 | 82,7 | 95,1 |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 79,0 | 104,1 | 77,8 | 77,5 | 92,4 |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 80,1 | 105,3 | 77,8 | 77,5 | 92,4 |
| [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 59,8 | 87,2 | 60,5 | 58,9 | 61,3 |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 59,4 | 75,4 | 55,1 | 60,3 | 67,8 |
| [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 56,2 | 76,0 | 50,7 | 58,5 | 53,5 |
| DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 37,4 | 38,2 | 27,0 | 31,3 | 53,5 |
| [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 32,6 | 27,8 | 31,6 | 30,4 | 32,9 |
| [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 25,5 | 38,0 | 25,7 | 31,0 | 30,7 |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 22,6 | 22,6 | 24,3 | 25,0 | 28,2 |
| [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 11,5 | 14,4 | 11,0 | 13,4 | 13,1 |
| [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 12,2 | 16,5 | 11,6 | 12,0 | 14,0 |
| [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 12,5 | 13,3 | 10,3 | 10,4 | 11,7 |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 9,4 | 11,9 | 8,6 | 9,1 | 10,5 |
| [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 8,1 | 10,1 | 8,0 | 0,0 | 4,0 |
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 5,1 | 5,9 | 4,6 | 4,6 | 4,9 |
| [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 3,2 | 4,9 | 3,1 | 3,1 | 3,6 |

## Anmerkungen

- Ein erster Messdurchgang wurde verworfen, weil der Rechner zeitweise gebremst war: Dasselbe Modell lieferte dort zwischen 35 und 139 Token/s. Alle Zahlen hier stammen aus dem zweiten Durchgang.
- Im zweiten Durchgang lag die Referenzmessung vor und nach jedem oMLX-Modell bei 140 bis 145 Token/s; kein Lauf musste wiederholt werden.
- Token/s misst die reine Erzeugung. Bei nachdenkenden Modellen zählt auch die Denkphase mit, deshalb ist ihr Token/s-Wert hoch, die Zeit bis zur fertigen Geschichte aber lang.
- Die beiden QAT-4-Bit-Modelle (lmstudio-community und mlx-community) haben in allen 15 Läufen wortgleiche Texte erzeugt, offenbar dieselben Gewichte unter zwei Namen.
- Die gpt-oss-Zahlen (Server LM Studio) sind nur eingeschränkt mit den oMLX-Zahlen vergleichbar: anderer Server und anderes Dateiformat (GGUF statt MLX), keine Referenzmessung, und während der Messung lud ein weiteres Programm auf demselben Rechner Modelle. Antworten brachen deshalb mehrfach ab und wurden wiederholt; bei zwei der drei Modelle wurden außerdem auffällig langsame Läufe neu gemessen. Der Wert von lmstudio-community/gpt-oss-20b (112 Token/s, im ersten Lauf 140) ist vermutlich durch diese Fremdlast gedrückt.
- Bei lmstudio-community/gpt-oss-20b verbrauchte das Nachdenken in 2 von 15 Läufen fast das ganze Limit von 4000 Token: einmal blieb der Text ganz aus (Italienisch), einmal wurde er abgeschnitten (Deutsch).
- FLUNG 8B lief auf einem anderen, langsameren Rechner (M1 Max, 32 GB) als alle anderen Modelle (M5 Max). Seine rund 5,5 Token/s sind deshalb nicht mit den übrigen Zahlen vergleichbar. Die Zeit je Geschichte gilt außerdem für deutlich kürzere Texte.
- Das gemma-4 31B heretic wurde über LM Studio gemessen, also ohne Referenzmessung. Seine 15 Läufe lagen aber eng beieinander (15,1 bis 15,7 Token/s) und ohne Abbruch. Es beginnt jede Antwort mit einer Denkphase von rund 260 Token; deshalb braucht es je Geschichte etwa doppelt so lange wie das gleich schnelle 31B-8-Bit-Modell.
- Die später über LM Studio gemessenen gemma-4-Modelle (31B mit 5 und 6 Bit, 26B als GGUF Q4_K_M) liefen ebenfalls ohne Referenzmessung. Während ihrer Messung wurden auf dem Rechner weitere Modelle heruntergeladen; LM Studio brach deshalb mehrfach Antworten ab oder verweigerte das Laden, und die fehlenden Läufe wurden in bis zu sechs Runden nachgeholt. Die gelungenen Läufe streuen kaum (31B 6 Bit: 19,9 bis 20,0 Token/s; 31B 5 Bit: 22,3 bis 22,4; 26B GGUF: 116,8 bis 118,0). Das 26B-GGUF denkt vor jeder Antwort rund 1150 Token lang nach und braucht deshalb 17 Sekunden je Geschichte, fast dreimal so lange wie die MLX-4-Bit-Varianten desselben Modells.
- Nachtest zum Server: Drei 31B-Modelle (5 Bit und zweimal 6 Bit) haben je eine deutsche Geschichte auch über oMLX geschrieben. Das Tempo war dasselbe wie über LM Studio: 22,5 statt 22,3 Token/s beim 5-Bit-Modell, 20,0 statt 19,9 bis 20,0 bei den 6-Bit-Modellen. Das Referenzmodell lief davor und danach mit 137,5 Token/s. Diese Nachtest-Läufe sind nicht in den Tabellen enthalten.
- Qwen4-35B-A3B lief auf einem dritten Server („Splash“) mit dessen Voreinstellungen: Denkstufe „low“ und spekulatives Dekodieren (der Server entwirft mehrere Token voraus und übernimmt die passenden). Deshalb schwankt das Tempo je Sprache stärker als bei den anderen Modellen (69 bis 86 Token/s; Deutsch und Italienisch am langsamsten). Eine Referenzmessung gab es nicht. Die Denkphase umfasst 300 bis 800 Token je Antwort.

# Lokale Modelle im Sprachtest: „Das Geheimnis der silbernen Taschenuhr“

## Fazit: zwei Modelle, dazu ein unzensiertes

Kein Modell im Test ist zugleich das sprachlich beste und das schnellste. Für Deutsch auf einem Apple M5 Max (128 GB) empfehlen sich deshalb zwei gemma-4-Modelle, je eines pro Aufgabe:

| Aufgabe | Modell | Deutsch | Ø Note | Token/s | Zeit je Geschichte | Größe |
|---|---|:---:|:---:|---:|---:|---:|
| Bestes Deutsch | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,5 | 1,46 | 20 | 45 s | 26,1 GB |
| Bester Mix aus Note und Tempo | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,8 | 1,70 | 139 | 5,8 s | 15,0 GB |
| Bestes unzensiertes | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,7 | 1,24 | 15 | 102 s | 27,4 GB |

- **Bestes Deutsch: das dichte 31B.** Die 6-Bit-Fassung von lmstudio-community hat die beste Deutsch-Note des Tests und blieb in allen drei deutschen Texten ohne harten Fehler (das gelang sonst nur dem 31B heretic, das aber mehr als doppelt so lange braucht). Die fünf 31B-Varianten liegen in Deutsch aber nur zwischen 1,5 und 1,8, und das ist bei drei Texten nicht belastbar. Wer Platz und Zeit sparen will, nimmt gleichwertig [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) (22 Token/s, 39 Sekunden, 22,3 GB).
- **Bester Mix: das 26B-A4B mit 4 Bit.** Es ist das schnellste Modell im Feld, rund 7-mal schneller als das 31B, und hat unter den 26B-Varianten die beste Deutsch-Note.
- **Bestes unzensiertes: das 31B heretic.** Es hat die beste Schnittnote des ganzen Tests (1,24) und blieb in Deutsch ebenfalls ohne harten Fehler. Es denkt aber vor jeder Antwort kurz nach und braucht deshalb 102 Sekunden je Geschichte. Die schnelle unzensierte Alternative ist [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) (139 Token/s, 6,5 Sekunden, Schnitt 1,76), in Deutsch mit 2,8 aber die schwächste gemma-4-Variante. Geprüft wurde nur die Sprache, nicht, wie weit die Modelle tatsächlich unzensiert antworten.
- **Der Unterschied in Deutsch:** Die Noten liegen nur drei Zehntel auseinander. Deutlicher ist es bei den harten Fehlern: Die 31B-Modelle machen im Schnitt 0,5 je deutscher Geschichte, das 26B-4-Bit 1,3.
- **Warum das 31B so viel langsamer ist:** Es ist ein dichtes Modell und rechnet für jedes Token alle 31 Milliarden Parameter durch. Das 26B-A4B ist ein Mixture-of-Experts-Modell (MoE) und nutzt je Token nur 3,8 seiner 26 Milliarden Parameter („A4B“ steht für 4 Milliarden aktive Parameter). Die Grenze setzt der Arbeitsspeicher: Beim 31B ergibt Modellgröße mal Token/s bei 5, 6 und 8 Bit jeweils rund 500 GB/s, also etwa die Speicherbandbreite des Rechners. Ein anderer Server ändert daran nichts; ein Nachtest über oMLX lief genauso schnell wie über LM Studio.
- **Ein größeres gemma-4 als MoE gibt es nicht** (Stand Dezember 2026): Das 26B-A4B ist das einzige MoE von Google. Auf Hugging Face finden sich nur wenig genutzte Community-Umbauten mit 6 oder 8 Milliarden aktiven Parametern. Das größere MoE einer anderen Familie, [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit), ist für Deutsch keine Alternative (Deutsch-Note 4,2, siehe Einzelergebnisse).
- **Beide zusammen** belegen rund 41 GB und passen gleichzeitig in den Speicher.

## Der Test

Neunzehn lokale Modelle (dreizehn gemma-4-Varianten, Qwen4-35B-A3B, Phi-4, drei gpt-oss-20b-Varianten und FLUNG 8B) haben dieselbe Kurzgeschichte in fünf Sprachen geschrieben, je dreimal. Gemessen wurde die Geschwindigkeit, benotet wurde die Sprache.

## Einzelergebnisse

- **Beste Wahl für Deutsch, wenn es schnell gehen soll:** [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) – Deutsch-Note 1,8, rund 139 Token/s, eine Geschichte in 5,8 Sekunden. Es ist das schnellste Modell im Feld, und in Deutsch liegen nur drei 31B-Modelle knapp davor (1,5 bis 1,7).
- **Beste Sprache insgesamt: die fünf 31B-Modelle.** Sie belegen die ersten fünf Plätze mit Schnittnoten von 1,24 bis 1,50: [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) (1,24), [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) (1,38), [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) (1,42), [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) (1,46) und [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) (1,50). In Deutsch stehen sie bei 1,5 bis 1,8, mit zusammen 8 harten Fehlern in 15 deutschen Texten. Die Abstände untereinander sind bei drei Texten je Sprache nicht belastbar.
- **Beim 31B kosten weniger Bits keine messbare Sprachqualität, bringen aber Tempo:** Das 5-Bit-Modell (22,3 GB) schafft 22 Token/s und braucht 39 Sekunden je Geschichte, die beiden 6-Bit-Modelle 20 Token/s und 41 bis 45 Sekunden, das 8-Bit-Modell 15 Token/s und 54 Sekunden. Das heretic braucht 102 Sekunden, weil es vor jeder Antwort kurz nachdenkt. Auch das schnellste 31B ist damit knapp 7-mal langsamer als das schnelle 26B-4-Bit-Modell.
- **Deutsch ist im Schnitt die schwierigste Sprache:** Bei gemma-4 und Phi-4 im Schnitt 1,4 harte Fehler je deutscher Geschichte, gegenüber 0,1 in Englisch und 0,4 bis 0,7 in Italienisch, Französisch und Spanisch. Typisch sind erfundene Wörter („tannten“, „Gedächängen“, „Schreibtlampe“, „silberlichen“), falsche Kasus und Genera. Die 31B-Modelle machen in Deutsch nur ein Drittel so viele harte Fehler (0,5 je Geschichte).
- **Die 4-Bit-Varianten des 26B-A4B liegen dicht beieinander:** 131 bis 139 Token/s und Schnittnoten von 1,68 bis 1,76. Bei drei Texten je Sprache sind diese Abstände Zufall. Die GGUF-Fassung ([lmstudio-community/gemma-4-26B-A4B-it-GGUF](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF), Q4_K_M, über LM Studio) reiht sich mit 1,82 ein. Nur die MXFP4-Variante fällt mit 2,14 etwas ab.
- **8 Bit lohnt sich beim 26B-A4B kaum:** Die doppelt so große 8-Bit-Variante hat den besten 26B-Schnitt (1,60), aber nur um ein Zehntel, ist in Deutsch sogar schwächer (2,5) und rund 30 % langsamer.
- **Nachdenken macht die Texte nicht besser, nur langsamer:** Das 26B-Modell mit Denkphase (q4_0-mlx-aligned), das 26B als GGUF (Q4_K_M) und Phi-4 schreiben nicht besser als die 4-Bit-Varianten ohne Denkphase, brauchen aber 21, 17 bzw. 69 Sekunden je Geschichte statt 6 bis 7. Phi-4 lieferte in 9 von 15 Läufen keinen vollständigen Text, weil das Nachdenken das Limit von 4000 Token aufbrauchte (dreimal gar kein Text, sechsmal abgeschnitten).
- **Qwen4-35B-A3B schreibt sehr gutes Englisch, aber schwaches Deutsch:** [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) kommt auf einen Schnitt von 2,94: Englisch 1,2 (kein harter Fehler), Spanisch 2,8, Französisch 3,2, Italienisch 3,3, Deutsch 4,2. In Deutsch stehen im Schnitt 7 harte Fehler je Geschichte, vor allem englische Wörter mitten im Satz („Der Zeiger stood erstarrt“, „Als sie their grandmother davon erzählte“), erfundene Wörter („nossoigen“, „Bleistiftsparse“) und Tippfehler („Papiirstückchen“). Auch in den anderen Sprachen rutschen englische Wörter und einmal chinesische Schriftzeichen in den Text. Die Lektoren nennen die Texte zugleich erzählerisch ambitionierter als die der anderen Modelle; das zählt in der Note nicht. Trotz MoE-Bauweise (3 Milliarden aktive Parameter) braucht es 19 Sekunden je Geschichte, weil es vor jeder Antwort rund 600 Token lang nachdenkt.
- **gpt-oss-20b ist sprachlich klar schwächer als gemma-4:** Die drei Varianten kommen auf Schnittnoten von 2,94 bis 3,74 und liegen damit hinter allen gemma-4-Modellen und Phi-4 (gemma-4: 1,24 bis 2,14; Phi-4: 2,56). Nur ihr Englisch ist brauchbar (1,7 bis 2,2). In Deutsch stehen 3,0 bis 4,8, mit im Schnitt 7 harten Fehlern je Geschichte: erfundene Wörter („filigrischen“, „Großmutterin“), falsches Genus („das Taschenuhr“). Französisch ist ähnlich schwach (6 harte Fehler je Geschichte). Schneller als die 4-Bit-Varianten des gemma-4 26B-A4B (6 bis 7 Sekunden je Geschichte) sind sie auch nicht: Sie brauchen 10 bis 15 Sekunden, weil jede Antwort mit einer Denkphase beginnt.
- **FLUNG 8B kann nur Englisch:** Das erste Textmodell von Black Forest Labs ([Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit)) schreibt ordentliches Englisch (Note 1,7, kein harter Fehler), in allen anderen Sprachen aber Wortsalat: Deutsch und Italienisch 6,0 (unbrauchbar), Französisch und Spanisch 5,0, mit 20 bis 45 harten Fehlern je Text. Beispiele aus den deutschen Texten: „malerigen Walden“, „langelzige Geschichte“, „der Taschenuhr“. Außerhalb des Englischen sind die Texte zudem nur halb so lang wie verlangt (170 bis 420 statt 500 bis 600 Wörter). Laut Modellkarte ist FLUNG ein Forschungsmodell, überwiegend auf Englisch trainiert.

Die Noten sind eine Tendenz, kein Messwert: drei Texte je Modell und Sprache, geprüft von einem KI-Lektor, nicht von einem Menschen gegengelesen.

## Gesamtübersicht

Noten von 1 (sehr gut) bis 6 (ungenügend), nur für die Sprache. Geschwindigkeit als Median über alle Läufe.

| Modell (Hugging Face) | Server | Größe | Deutsch | Englisch | Italienisch | Französisch | Spanisch | Ø Note | Wörter/s | Token/s | Zeit je Geschichte |
|---|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|---:|---:|
| [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | LM Studio | 27,39 GB | 1,7 | 1,0 | 1,2 | 1,3 | 1,0 | **1,24** | 4,9 | 15,3 | 102,2 s |
| [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | oMLX | 33,02 GB | 1,8 | 1,0 | 1,3 | 1,3 | 1,5 | **1,38** | 9,4 | 14,9 | 53,8 s |
| [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | LM Studio | 26,12 GB | 1,7 | 1,2 | 1,2 | 1,7 | 1,3 | **1,42** | 12,3 | 19,9 | 41,2 s |
| [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | LM Studio | 26,12 GB | 1,5 | 1,3 | 1,5 | 1,8 | 1,2 | **1,46** | 11,7 | 19,9 | 44,9 s |
| [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | LM Studio | 22,28 GB | 1,8 | 1,2 | 1,5 | 1,7 | 1,3 | **1,50** | 13,1 | 22,3 | 38,8 s |
| [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | oMLX | 27,34 GB | 2,5 | 1,2 | 1,3 | 1,7 | 1,3 | **1,60** | 60,3 | 97,2 | 8,8 s |
| [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | oMLX | 15,26 GB | 2,3 | 1,3 | 1,8 | 1,7 | 1,3 | **1,68** | 81,9 | 131,1 | 6,7 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | oMLX | 15,26 GB | 2,3 | 1,3 | 1,8 | 1,7 | 1,3 | **1,68** | 81,9 | 131,9 | 6,7 s |
| [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | oMLX | 15,00 GB | 1,8 | 1,7 | 2,0 | 1,3 | 1,7 | **1,70** | 86,7 | 138,9 | 5,8 s |
| [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | oMLX | 15,00 GB | 2,8 | 1,2 | 1,7 | 1,8 | 1,3 | **1,76** | 86,6 | 138,6 | 6,5 s |
| [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | oMLX | 15,44 GB | 2,0 | 2,8 | 1,3 | 1,5 | 1,2 | **1,76** | 25,0 | 121,9 | 21,2 s |
| [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | LM Studio | 16,76 GB | 2,3 | 1,5 | 1,8 | 2,0 | 1,5 | **1,82** | 31,6 | 117,6 | 17,2 s |
| [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | oMLX | 14,23 GB | 2,3 | 2,0 | 1,8 | 2,3 | 2,3 | **2,14** | 84,9 | 135,5 | 6,2 s |
| [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | oMLX | 8,06 GB | 2,3 | 1,2 | 1,7 | 4,8 | 2,8 | **2,56** | 7,6 | 58,0 | 69,1 s |
| [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | LM Studio | 11,28 GB | 3,0 | 1,7 | 4,3 | 3,5 | 2,2 | **2,94** | 57,2 | 112,0 | 10,9 s |
| [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | Splash | 59,90 GB | 4,2 | 1,2 | 3,3 | 3,2 | 2,8 | **2,94** | 30,6 | 78,4 | 19,0 s |
| [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | LM Studio | 10,82 GB | 4,0 | 2,2 | 2,8 | 4,2 | 2,8 | **3,20** | 60,9 | 147,7 | 10,0 s |
| DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | LM Studio | 14,82 GB | 4,8 | 2,2 | 4,0 | 4,0 | 3,7 | **3,74** | 37,4 | 103,5 | 15,2 s |
| [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | MLX-Skript (M1 Max) | 9,61 GB | 6,0 | 1,7 | 6,0 | 5,0 | 5,0 | **4,74** | 3,2 | 5,4 | 88,4 s |

## Nicht gewertet

- [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) (14,51 GB): Basismodell ohne Instruktions-Training („-it“ fehlt im Namen). Es lieferte in zwei deutschen Probeläufen nur Wortsalat und wurde nicht weiter getestet.
- [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) (33,80 GB): Basismodell ohne Instruktions-Training („-it“ fehlt im Namen). In 14 von 15 Läufen kam keine Geschichte heraus: Es wiederholte den Auftrag oder einzelne Zeichen bis zum Token-Limit, schrieb nur einen Satz oder gar nichts. Nur ein italienischer Lauf ergab eine Geschichte.
- [lmstudio-community/gpt-oss-120b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-120b-GGUF) (59,03 GB): liegt als GGUF-Datei vor und lässt sich über oMLX nicht laden. Über LM Studio scheiterte das Laden auch nach mehreren Versuchen („Engine protocol startup was aborted“). Nicht getestet.
- [lmstudio-community/phi-4-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/phi-4-GGUF) (8,43 GB): liegt als GGUF-Datei vor und lässt sich über oMLX nicht laden. Über LM Studio brach jede Antwort nach wenigen Sekunden ab (die Engine wurde mitten in der Antwort beendet). Nicht getestet.

## Berichte

- [Deutsch](deutsch.md): Noten und gefundene Fehler je Modell
- [Englisch](englisch.md): Noten und gefundene Fehler je Modell
- [Italienisch](italienisch.md): Noten und gefundene Fehler je Modell
- [Französisch](franzoesisch.md): Noten und gefundene Fehler je Modell
- [Spanisch](spanisch.md): Noten und gefundene Fehler je Modell
- [Geschwindigkeit](geschwindigkeit.md): Token/s, Wörter/s, Zeit je Geschichte, Denk-Token
- [Geschichten](geschichten/): alle erzeugten Texte im Wortlaut, nach Sprache

## Testaufbau

- Rechner: Apple M5 Max mit 128 GB. Server-Software: oMLX für die MLX-Modelle (gemma-4, Phi-4), LM Studio für die GGUF-Modelle (gpt-oss, gemma-4 26B Q4_K_M) und die später nachgeladenen gemma-4-31B-Modelle; dazu ein dritter Server („Splash“) für Qwen4-35B-A3B; alle mit OpenAI-kompatibler Schnittstelle. Ausnahme FLUNG 8B: Weder oMLX noch LM Studio führen es aus, es lief deshalb mit dem Skript der MLX-Umsetzung auf einem Apple M1 Max mit 32 GB (`bench_flung.py`)
- Aufgabe: eine Kurzgeschichte von 500 bis 600 Wörtern mit dem Titel „Das Geheimnis der silbernen Taschenuhr“; Auftrag und Titel jeweils in der Zielsprache (Wortlaut in `bench.py`)
- Fünf Sprachen, je drei Läufe pro Modell mit den Seeds 42, 43 und 44
- Temperatur 0,7; kein System-Prompt; Streaming; höchstens 4000 Token je Antwort. FLUNG 8B arbeitet anders (es verfeinert 128 Token gleichzeitig) und lief mit seinen Voreinstellungen: 64 Schritte je Block, Temperatur 0,3, top-p 0,9, ohne Streaming
- Vor der Messung wird das Modell geladen, die Ladezeit zählt nicht zur Zeit je Geschichte
- Bremsschutz (nur oMLX): Vor und nach jedem Modell wird ein Referenzmodell gemessen (ungebremst rund 140 Token/s). Liegt es unter 120 Token/s, wird gewartet und wiederholt. Über LM Studio gab es keine Referenzmessung; dort wurden nur Läufe wiederholt, die deutlich langsamer waren als die übrigen desselben Modells
- Skripte: `bench.py` (Messung), `noten.py` (Noten aus den Fehlerlisten), `make_reports.py` (Berichte); Rohdaten unter `results/<sprache>/run<n>/`, Fehlerlisten unter `bewertung/pruefung/`

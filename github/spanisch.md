# Spanisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar. Ob ein Text als unbrauchbar gilt (Note 6,0), entscheidet der Lektor der jeweiligen Sprache; bei FLUNG 8B haben die Lektoren für Deutsch und Italienisch so entschieden, die für Französisch und Spanisch bei ähnlich vielen Fehlern knapp nicht (Note 5,0). Der Schlüssel zählt Fehler je Text, nicht je Wort: Kurze Texte wie die von FLUNG kommen dabei eher zu gut weg. Die Texte wurden in sieben Chargen geprüft. In der letzten Charge (die vier zuletzt über LM Studio gemessenen gemma-4-Modelle) hat der Französisch-Lektor nach eigener Angabe Wortwiederholungen etwas konsequenter angestrichen als zuvor und den fehlenden Bindestrich in „fer blanc“ als harten Fehler gezählt; das kann die Französisch-Noten dieser vier Modelle um einige Zehntel verschlechtert haben.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,0 | Je Geschichte im Schnitt 0,0 harte und 0,3 weiche Fehler | 4,9 | [Texte](geschichten/es/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md) |
| 2 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler | 28,2 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 3 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,2 | Je Geschichte im Schnitt 0,3 harte und 0,3 weiche Fehler | 11,7 | [Texte](geschichten/es/gemma-4-31b-it-mlx@6bit.md) |
| 4 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,0 weiche Fehler | 95,9 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 5 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 92,4 | [Texte](geschichten/es/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 6 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 92,4 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-4bit.md) |
| 7 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 67,8 | [Texte](geschichten/es/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 8 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 13,1 | [Texte](geschichten/es/gemma-4-31b-it-mlx@5bit.md) |
| 9 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 14,0 | [Texte](geschichten/es/gemma-4-31b-it.md) |
| 10 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 1,5 | Je Geschichte im Schnitt 1,0 harte und 0,3 weiche Fehler | 32,9 | [Texte](geschichten/es/lmstudio-community--gemma-4-26b-a4b-it.md) |
| 11 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,5 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 10,5 | [Texte](geschichten/es/gemma-4-31B-it-MLX-8bit.md) |
| 12 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,7 | Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler | 100,5 | [Texte](geschichten/es/gemma-4-26b-a4b-it-4bit.md) |
| 13 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 2,2 | Je Geschichte im Schnitt 1,3 harte und 3,0 weiche Fehler | 53,5 | [Texte](geschichten/es/lmstudio-community--gpt-oss-20b.md) |
| 14 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,3 | Je Geschichte im Schnitt 1,7 harte und 3,3 weiche Fehler | 95,1 | [Texte](geschichten/es/gemma-4-26b-a4b-it-mxfp4.md) |
| 15 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 2,8 | Je Geschichte im Schnitt 3,0 harte und 3,0 weiche Fehler | 61,3 | [Texte](geschichten/es/unsloth--gpt-oss-20b.md) |
| 16 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 2,8 | Je Geschichte im Schnitt 2,3 harte und 4,3 weiche Fehler | 30,7 | [Texte](geschichten/es/mlx-community--Qwen4-35B-A3B-8bit.md) |
| 17 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 2,8 | 1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,5 harte und 1,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 4,0 | [Texte](geschichten/es/Phi-4-reasoning-plus-MLX-4bit.md) |
| 18 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 3,7 | Je Geschichte im Schnitt 5,0 harte und 5,3 weiche Fehler | 53,5 | [Texte](geschichten/es/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |
| 19 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 5,0 | Je Geschichte im Schnitt 24,3 harte und 8,7 weiche Fehler | 3,6 | [Texte](geschichten/es/flung-8b-MLX-8bit.md) |
| 20 | [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen | 6,1 | [Texte](geschichten/es/gemma-4-31b.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 1,0

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/es/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md)

Je Geschichte im Schnitt 0,0 harte und 0,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „Se encontraba en el mismo jardín“ – Bezugsfehler: zuvor war von keinem Garten die Rede (Julián saß im «salón»), «el mismo» läuft ins Leere; gemeint etwa «Se encontraba en el jardín de la casa».

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 1,2

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „Lo más extraño era su peso; era inusualmente pesado“ – Störende Wiederholung desselben Wortstamms im selben Satz («peso … pesado»); besser «Lo más extraño era su peso, inusualmente grande» oder «pesaba mucho más de lo normal».
- „es solo una cáscara; la verdadera magia residía“ – Tempusbruch innerhalb eines Satzes (Präsens «es» neben Imperfekt «residía»); einheitlich «es … reside» oder «era … residía».
- „El mecanismo no era de los engranajes convencionales de latón o acero“ – Schiefe Konstruktion («no era de los engranajes»); idiomatisch «El mecanismo no tenía los engranajes convencionales de latón o acero» bzw. «no estaba hecho de los engranajes convencionales».

## lmstudio-community/gemma-4-31B-it-MLX-6bit – Note 1,2

[lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) · [Texte](geschichten/es/gemma-4-31b-it-mlx@6bit.md)

Je Geschichte im Schnitt 0,3 harte und 0,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Harte Fehler (Auswahl)**

- „la estructura de quien somos“ – Fehlende Numeruskongruenz zwischen Relativpronomen und Verb: «la estructura de quienes somos».

**Weiche Fehler (Auswahl)**

- „El mundo giró violentamente y volvió a despertar“ – Bezugsfehler: grammatisch «erwacht» die Welt, gemeint ist Julián; besser «El mundo giró violentamente y Julián despertó en el silencio de su taller».

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 1,3

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 1,0

**Harte Fehler (Auswahl)**

- „recorriendo sus venientes“ – «venientes» existiert nicht; korrekt «recorriendo sus venas».

**Weiche Fehler (Auswahl)**

- „Durante años, Elías ignoró la advertencia“ – Sinnfehler: gemeint ist das Gegenteil, denn erst danach «decidió desafiar» er die Warnung; korrekt «Durante años, Elías respetó la advertencia».
- „comprendiendo que la belleza de la vida reside“ – Störende Wiederholung in benachbarten Sätzen («Comprendió que … comprendiendo que»); besser «consciente de que» oder «sabiendo que».
- „permaneció suspendida en el vacío“ – Störende Wiederholung in direkt aufeinanderfolgenden Sätzen («quedó suspendida en el aire … permaneció suspendida en el vacío»); einmal variieren, z. B. «permaneció detenida en el vacío».

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 1,3

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/es/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,5

**Harte Fehler (Auswahl)**

- „La primera vez que lo dio cuerda“ – Falsches Pronomen (Loísmo): «dar cuerda a algo» verlangt das indirekte Objekt: «La primera vez que le dio cuerda».

**Weiche Fehler (Auswahl)**

- „para alimentar la estática del universo“ – Schiefe Wortwahl: «la estática» bezeichnet die Statik bzw. Störrauschen; gemeint ist «la quietud» oder «la inmovilidad del universo».
- „Elías sintió una extraña sensación de calma“ – Pleonasmus «sentir una sensación»; besser «Elías experimentó una extraña sensación de calma» oder «sintió una extraña calma».
- „su voz sonando clara y joven“ – Absolute Gerundialkonstruktion nach englischem Muster («his voice sounding …»); idiomatisch «con una voz clara y joven» oder «y su voz sonaba clara y joven».
- „momentos que valieran la pena ser rescatados“ – Schiefe Konstruktionsmischung aus «valer la pena» und «merecer»; korrekt «momentos que valiera la pena rescatar» oder «que merecieran ser rescatados».

*Texte wortgleich mit gemma-4-26B-A4B-it-qat-4bit (gleiche Gewichte); Bewertung übernommen.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 1,3

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-4bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,5

**Harte Fehler (Auswahl)**

- „La primera vez que lo dio cuerda“ – Falsches Pronomen (Loísmo): «dar cuerda a algo» verlangt das indirekte Objekt: «La primera vez que le dio cuerda».

**Weiche Fehler (Auswahl)**

- „para alimentar la estática del universo“ – Schiefe Wortwahl: «la estática» bezeichnet die Statik bzw. Störrauschen; gemeint ist «la quietud» oder «la inmovilidad del universo».
- „Elías sintió una extraña sensación de calma“ – Pleonasmus «sentir una sensación»; besser «Elías experimentó una extraña sensación de calma» oder «sintió una extraña calma».
- „su voz sonando clara y joven“ – Absolute Gerundialkonstruktion nach englischem Muster («his voice sounding …»); idiomatisch «con una voz clara y joven» oder «y su voz sonaba clara y joven».
- „momentos que valieran la pena ser rescatados“ – Schiefe Konstruktionsmischung aus «valer la pena» und «merecer»; korrekt «momentos que valiera la pena rescatar» oder «que merecieran ser rescatados».

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 1,3

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/es/gemma-4-26B-A4B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „ofrecía una resistencia férrea, como si el tiempo mismo se resistiera“ – Störende Wiederholung desselben Wortstamms im selben Satz («resistencia … se resistiera»); besser «como si el tiempo mismo se negara a ser manipulado».
- „el sonido de la lluvia se detuvo, quedando suspendido en el aire como gotas de cristal estáticas“ – Sinnfehler: grammatisch bleibt «el sonido» wie Tropfen in der Luft hängen; gemeint ist der Regen: «la lluvia se detuvo, suspendida en el aire como gotas de cristal».
- „Con un esfuerzo sobrehumano, Elías no intentó detener el reloj“ – Schiefe Logik: eine «übermenschliche Anstrengung» wird mit einer Verneinung verbunden; besser «Elías dejó de intentar detener el reloj y, con un esfuerzo sobrehumano, lo aceptó».
- „su rítmico y mundano sonido“ – Falscher Freund aus dem Englischen («mundane»): «mundano» bedeutet weltlich/mondän; gemeint ist «corriente», «cotidiano» oder «vulgar».

## lmstudio-community/gemma-4-31B-it-MLX-5bit – Note 1,3

[lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) · [Texte](geschichten/es/gemma-4-31b-it-mlx@5bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „grabado con runas que no pertenecían a ningún idioma conocido y una esfera sin agujas“ – Schiefe Koordination: grammatisch wäre die Uhr auch «mit einem Zifferblatt graviert»; korrekt «… y con una esfera sin agujas».
- „un mundo de estatua“ – Schiefer Singular, wirkt wie ein Versehen; gemeint «un mundo de estatuas».
- „impulsado por una curiosidad impulsiva“ – Störende Wiederholung desselben Wortstamms; besser «movido por una curiosidad impulsiva».
- „susurró el anciano“ – Sinnfehler: der Großvater erscheint in dieser Szene ausdrücklich «joven y vigoroso»; gemeint «susurró el abuelo».

## mlx-community/gemma-4-31b-it-6bit – Note 1,3

[mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) · [Texte](geschichten/es/gemma-4-31b-it.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,5

**Harte Fehler (Auswahl)**

- „no debía ser dado cuerda“ – Ungrammatisches Passiv (das indirekte Objekt kann nicht Subjekt werden): «no se le debía dar cuerda a aquel objeto».

**Weiche Fehler (Auswahl)**

- „veía quién se había sentado allí hace una hora“ – Tempusbruch in der Vergangenheitserzählung: «hacía una hora» bzw. «una hora antes» statt «hace una hora».
- „una dirección que el mecanismo resistía“ – Unidiomatisch transitiv gebrauchtes «resistir» (nach engl. «resisted»); besser «una dirección a la que el mecanismo se resistía».
- „como un diamante suspendido en el vacío“ – Störende Wiederholung im selben Satz («quedó suspendida … suspendido»); besser «como un diamante flotando en el vacío».
- „no permitía retroceder la existencia“ – «retroceder» ist intransitiv; idiomatisch «no permitía hacer retroceder la existencia» oder «rebobinar la existencia».

## lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M) – Note 1,5

[lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) · [Texte](geschichten/es/lmstudio-community--gemma-4-26b-a4b-it.md)

Je Geschichte im Schnitt 1,0 harte und 0,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 1,5

**Harte Fehler (Auswahl)**

- „un latido que no seguían las leyes“ – Fehlende Numeruskongruenz: Subjekt ist «un latido», also «que no seguía las leyes».
- „la memoria es su dueño“ – Fehlende Genuskongruenz des Prädikatsnomens mit dem femininen Subjekt: «la memoria es su dueña».
- „cualquier otra reliquidad“ – Nicht existierendes Wort: korrekt «cualquier otra reliquia».

**Weiche Fehler (Auswahl)**

- „bajo el manto de la negligencia“ – Falscher Freund zu engl. «neglect»: gemeint ist Vernachlässigung, also «bajo el manto del abandono» oder «del descuido».

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,5

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/es/gemma-4-31B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 2,0 / 1,0

**Harte Fehler (Auswahl)**

- „prefería la incertidumbre de la vejez que la soledad de un instante infinito“ – Falsche Rektion: «preferir» verlangt bei Substantiven «a», nicht «que»: «prefería la incertidumbre de la vejez a la soledad de un instante infinito».

**Weiche Fehler (Auswahl)**

- „grabado con runas que no pertenecían a ningún alfabeto conocido y una esfera sin manecillas“ – Schiefe Koordination: grammatisch wäre die Uhr auch «mit einem Zifferblatt graviert»; korrekt «… y con una esfera sin manecillas».
- „unas arrugas profundas que surcaban sus ojos“ – Schiefe Kollokation: Falten durchfurchen die Stirn oder das Gesicht, nicht die Augen; besser «que rodeaban sus ojos» oder «que surcaban su frente».
- „cerró la cerradura“ – Redundanz mit demselben Wortstamm; besser «echó la llave» oder «cerró la caja con llave».
- „el silencio se volvió absoluto“ – Störende Wiederholung im selben Satz («se volvió sólido como el diamante … se volvió absoluto»); einmal variieren, z. B. «el silencio se hizo absoluto».

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 1,7

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/es/gemma-4-26b-a4b-it-4bit.md)

Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 2,5

**Harte Fehler (Auswahl)**

- „No había piezas faltas“ – «faltas» ist hier falsch gebildet; korrekt «No faltaban piezas» oder «No había piezas faltantes».
- „el guardiño de su existencia“ – «guardiño» existiert nicht; korrekt «el guardián de su existencia».
- „—pregó Mateo“ – «pregó» ist keine spanische Verbform; korrekt «preguntó Mateo».

**Weiche Fehler (Auswahl)**

- „cada segundo sería un tesoro y cada segundo, una aventura“ – Störende Wiederholung im selben Satz, die wie ein Versehen wirkt; besser «cada segundo sería un tesoro y cada minuto, una aventura» oder «un tesoro y una aventura».
- „sin dejar rastro de lo que había perdido“ – Störende Wiederholung von «rastro» im selben Satz («No había rastro de Julián … sin dejar rastro»); eines der beiden ersetzen, z. B. «sin dejar huella».
- „una tarde, mientras el sol se ponía tras las montañas“ – Störende Wiederholung: die Szene wurde direkt zuvor schon mit «Una tarde de otoño» eingeführt; das zweite «una tarde» streichen.
- „no pudo contener la tentación“ – Falsche Kollokation: man sagt «resistir la tentación» (bzw. «contener el impulso»).

## lmstudio-community/gpt-oss-20b-GGUF (MXFP4) – Note 2,2

[lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) · [Texte](geschichten/es/lmstudio-community--gpt-oss-20b.md)

Je Geschichte im Schnitt 1,3 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 2,5 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „donde parecía haber sido oculta algo“ – Fehlende Kongruenz: «algo» ist maskulin/neutral, also «oculto»; besser «donde parecía haberse ocultado algo».
- „las engranajes del objeto“ – Falsches Genus: «engranaje» ist maskulin, also «los engranajes del objeto».
- „la vieja ático“ – Falsches Genus: «ático» ist maskulin, also «del viejo ático».
- „recordándole a todos los que lo llevaban“ – Fehlende Numeruskongruenz des Pronomens mit dem pluralischen Objekt: «recordándoles a todos los que lo llevaban».

**Weiche Fehler (Auswahl)**

- „Decidió que ese día iría al río Grande“ – Schiefer Zeitbezug: die Szene spielt nachts, der Aufbruch erfolgt erst am Morgen; gemeint «al día siguiente».
- „tomó el reloj bajo su brazo“ – Schiefe Formulierung: eine Taschenuhr trägt man nicht «unter dem Arm»; besser «se guardó el reloj en el bolsillo» oder «tomó el reloj».
- „justo fuera de San Lorenzo“ – Lehnübersetzung von engl. «just outside»; idiomatisch «a las afueras de San Lorenzo».
- „filigranas que se desprendían“ – Falsche Wortwahl: «desprenderse» heißt sich ablösen; gemeint «que se extendían» oder «se ramificaban».
- „un latido que recordaba viejos recuerdos“ – Störende Wiederholung desselben Wortstamms («recordaba … recuerdos»); besser «que evocaba viejos recuerdos».
- „La letra hablaba de amor“ – Falscher Freund: «letra» ist die Handschrift bzw. der Liedtext; gemeint «La carta hablaba de amor».

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 2,3

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/es/gemma-4-26b-a4b-it-mxfp4.md)

Je Geschichte im Schnitt 1,7 harte und 3,3 weiche Fehler

Einzelnoten der Läufe: 3,0 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „una vieja llarra“ – «llarra» ist kein spanisches Wort; die Stelle ist unverständlich (gemeint evtl. «llave» oder «guitarra»).
- „los círcos concéntricos“ – Verstümmeltes Wort; korrekt «los círculos concéntricos» (so auch weiter oben im Text).
- „Intentó lamento la llanura de la plata“ – Ungrammatischer Wortsalat: nach «Intentó» fehlt ein Infinitiv, «lamento» und «llanura» ergeben keinen Sinn; gemeint etwa «Intentó palpar la lisura de la plata».
- „la lona de tercielo“ – «tercielo» ist kein spanisches Wort; gemeint ist «terciopelo». Zudem passt «lona» (Segeltuch) nicht; korrekt etwa «el forro de terciopelo».
- „el sonido del tráfico lloviznaba afuera se desvaneció“ – Satzbau zerstört: das Verb «lloviznaba» steht ohne syntaktische Anbindung und ergibt keinen Sinn; korrekt etwa «el sonido del tráfico de afuera se desvaneció».

**Weiche Fehler (Auswahl)**

- „su peso lúgubre“ – Schiefe Kollokation: ein Gewicht kann nicht «lúgubre» (düster, schaurig) sein; gemeint etwa «su peso inusual».
- „a pesar de no haber sido lidiado durante décadas“ – Falsche Wortwahl/Sinnfehler: «lidiar» heißt kämpfen bzw. einen Stier bekämpfen; gemeint ist «a pesar de que nadie le había dado cuerda durante décadas».
- „como si el metal hubiera sido liso desde siempre“ – Störende Wiederholung im selben Satz («estaba lisa … hubiera sido liso»); besser «como si nunca hubiera tenido grabado alguno».
- „una vieja llantera“ – Sinnwidrige Wortwahl: «llantera» bedeutet umgangssprachlich Heulerei bzw. regional Reifenwerkstatt und ist als geerbter Gegenstand unverständlich.
- „gotas de cristal liofilizado“ – Falsche Wortwahl: «liofilizado» heißt gefriergetrocknet und passt nicht zu Glas; besser einfach «gotas de cristal».
- „Durante semanas, Julián lidiaba con la tentación“ – Aspektfehler: bei abgeschlossener Zeitspanne mit «durante semanas» steht das indefinido: «lidió con la tentación» (idiomatischer: «luchó contra la tentación»).

## unsloth/gpt-oss-20b-GGUF (Q4_K_S) – Note 2,8

[unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) · [Texte](geschichten/es/unsloth--gpt-oss-20b.md)

Je Geschichte im Schnitt 3,0 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 3,0 / 3,0 / 2,5

**Harte Fehler (Auswahl)**

- „sin imaginarle que“ – Überzähliges Pronomen: korrekt «sin imaginar que».
- „mucho más literal del que la ciencia ficción“ – Falsche Vergleichskonstruktion: «mucho más literal de lo que la ciencia ficción alguna vez describió».
- „se desvanía“ – Falsche Verbform: das Imperfekt von «desvanecerse» lautet «se desvanecía».
- „un viejo relojesero“ – Nicht existierendes Wort: korrekt «un viejo relojero».
- „Se dio cuenta entonces que“ – Queísmo: «darse cuenta» verlangt «de»: «Se dio cuenta entonces de que».
- „se dio cuenta que no había pasado“ – Erneut Queísmo: «se dio cuenta de que no había pasado»; zudem fehlt vor dem Teilsatz eine Konjunktion («y se dio cuenta …»).
- „Mateo les contaba la historia“ – Fehlende Numeruskongruenz: Bezugswort ist das singularische «alguien», also «Mateo le contaba la historia».
- „Pasó las primeras horas de esa noche a estudiar“ – Falsche Konstruktion: «pasar + Zeitangabe» verlangt das Gerundium: «Pasó las primeras horas de esa noche estudiando».

**Weiche Fehler (Auswahl)**

- „las voces de Marta“ – Schiefer Plural für eine einzelne Sprecherin; gemeint «la voz de Marta».
- „empezó a hacer un tic más“ – Schiefe Formulierung: ein einzelnes Ticken kann man nicht «zu machen beginnen»; besser «Cuando el reloj dio un tic más».
- „Luis volvió al presente con su casa en silencio“ – Unidiomatische Fügung und inhaltliche Dopplung (die Rückkehr in die Gegenwart wurde kurz zuvor bereits erzählt); besser «Luis se encontró de nuevo en su casa silenciosa».
- „un filigranado finísimo“ – Unübliche Bildung; idiomatisch «una filigrana finísima» oder «un afiligranado finísimo».
- „No tardaba en notar que“ – Tempus-/Aspektbruch: nach «siempre había sentido» passt «No había tardado en notar» bzw. «No tardó en notar».
- „el mundo estaba cambiado“ – Unidiomatisch; üblich «el mundo había cambiado».

## mlx-community/Qwen4-35B-A3B-8bit – Note 2,8

[mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) · [Texte](geschichten/es/mlx-community--Qwen4-35B-A3B-8bit.md)

Je Geschichte im Schnitt 2,3 harte und 4,3 weiche Fehler

Einzelnoten der Läufe: 3,0 / 2,5 / 3,0

**Harte Fehler (Auswahl)**

- „con el工具 fino de apuntar“ – Chinesische Schriftzeichen mitten im Satz («工具» = Werkzeug); korrekt etwa «con la herramienta fina de relojero» bzw. «con el punzón fino».
- „le daba cuerda a los relojes del pueblo entero“ – Fehlende Numeruskongruenz des Pronomens mit dem pluralischen Objekt: «les daba cuerda a los relojes».
- „por qué lo hacía tanto cuidado“ – Fehlende Präposition: «por qué lo hacía con tanto cuidado».
- „sin excuses“ – Fremdsprachiges Wort (englisch/französisch): korrekt «sin excusas».
- „cuando lo hacían el ataúd“ – Falsches Pronomen bzw. zerbrochene Konstruktion: «cuando le hacían el ataúd» oder «cuando lo metían en el ataúd».
- „miedo de romperlo“ – Fehlende Präposition: «con miedo de romperlo».
- „Yo lo doy cuerda“ – Falsches Pronomen (Loísmo): «dar cuerda a algo» verlangt das indirekte Objekt: «Yo le doy cuerda».

**Weiche Fehler (Auswahl)**

- „contra la almohada de su silla“ – Falsche Wortwahl: ein Stuhl hat ein «cojín», kein «almohada»; gemeint etwa «contra el cojín de su silla».
- „el taller de su nombre“ – Schiefe Fügung; gemeint «el taller que llevaba su nombre».
- „El otro lo parecía menos“ – Bezugsfehler: «lo» hat kein Bezugswort (weniger was?); gemeint etwa «El otro parecía menos minero».
- „Nunca ponía hora en sus propios regalos“ – Unverständliche Formulierung; der Satz ergibt keinen klaren Sinn (gemeint evtl. «Nunca ponía en hora sus propios relojes»).
- „Pasé las tres y veinte de aquella tarde“ – Sinnfehler: eine Uhrzeit kann man nicht «verbringen»; gemeint etwa «Pasé tres horas y veinte minutos de aquella tarde» oder «Pasé hasta las tres y veinte».
- „Pierde siete minutos cada día“ – Lehnübersetzung von engl. «loses seven minutes»; idiomatisch «Atrasa siete minutos cada día».

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 2,8

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/es/Phi-4-reasoning-plus-MLX-4bit.md)

1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,5 harte und 1,0 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 1,5 / 1,0 / 6,0

**Harte Fehler (Auswahl)**

- „Diego desdoblo la carta“ – Fehlender Akzent in der Verbform des indefinido: «Diego desdobló la carta».

**Weiche Fehler (Auswahl)**

- „una pequeña abertura en el costado del reloj se abrió lentamente“ – Redundanz mit demselben Wortstamm («abertura … se abrió»); besser «una pequeña tapa en el costado del reloj se abrió» oder «apareció una pequeña abertura».
- „escrita en letra de su abuelo“ – Unidiomatische Präpositionalfügung; üblich ist «escrita con la letra de su abuelo» oder «de puño y letra de su abuelo».

## DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) – Note 3,7

DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) · [Texte](geschichten/es/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md)

Je Geschichte im Schnitt 5,0 harte und 5,3 weiche Fehler

Einzelnoten der Läufe: 4,0 / 4,0 / 3,0

**Harte Fehler (Auswahl)**

- „delicados filigranos“ – Falsches Genus bzw. falsche Form: das Wort lautet «filigrana» (feminin), also «delicadas filigranas».
- „tinta casi negra y mármolina“ – «mármolina» existiert so nicht (allenfalls «marmolina» ohne Akzent als Baustoff) und ergibt hier keinen Sinn; streichen oder z. B. «tinta casi negra».
- „que abriaba el acceso“ – Falsche Verbform: das Imperfekt von «abrir» lautet «abría».
- „no es en tesoros materiales“ – ser/estar verwechselt: «La verdadera herencia no está en tesoros materiales».
- „sus lágrimas mezclaban con el brillo“ – Fehlendes Reflexivpronomen: «sus lágrimas se mezclaban con el brillo».
- „una cámara secre llena“ – Verstümmeltes Wort: «una cámara secreta llena».
- „había pasado desapercibla“ – Nicht existierendes Wort: korrekt «había pasado desapercibida».
- „ambos sonriendo“ – Fehlende Genuskongruenz: Marta und ihre Großmutter sind weiblich, also «ambas sonriendo» (zudem idiomatisch «en brazos de su abuela» statt «en las manos»).

**Weiche Fehler (Auswahl)**

- „fotografías amarilladas“ – Unübliche Bildung; idiomatisch «fotografías amarillentas».
- „Su pulsera estaba incrustada“ – Sinnfehler: eine Taschenuhr hat kein Armband («pulsera»); gemeint «su caja» oder «su tapa», zudem besser «adornada con» statt «incrustada con».
- „descubriendo un pasadoble en la pared“ – Falsches Wort: «pasadoble» ist ein Tanz bzw. Musikstück; gemeint «un pasadizo» oder «un panel falso».
- „Sus manos temblorosas“ – Störende Wiederholung direkt nach «recuerdos que parecían temblar» im Satz davor.
- „que la viuda encontró“ – Sinnfehler: «la viuda» hat keinen Bezug im Text; gemeint ist Marta («que encontró en un cajón»).
- „la ventana del horóscopo de la caja“ – Unverständliche Wortwahl: ein «Horoskopfenster» gibt es an einer Uhr nicht; gemeint evtl. «la ventanilla de la caja».

## Xylolabs/flung-8b-MLX-8bit – Note 5,0

[Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) · [Texte](geschichten/es/flung-8b-MLX-8bit.md)

Je Geschichte im Schnitt 24,3 harte und 8,7 weiche Fehler

Einzelnoten der Läufe: 5,0 / 5,0 / 5,0

**Harte Fehler (Auswahl)**

- „antiguo y iluminado“ – Vor mit «i» anlautendem Wort wird «y» zu «e»: «antiguo e iluminado».
- „se brillaban“ – «brillar» ist nicht reflexiv: «brillaban».
- „los sombras“ – Falsches Genus: «las sombras».
- „páltas“ – Nicht existierendes Wort; gemeint evtl. «placas» oder «puertas».
- „ocesperado“ – Nicht existierendes Wort; gemeint evtl. «esperado» oder «olvidado».
- „una pladera dorada“ – «pladera» existiert nicht; gemeint evtl. «una placa dorada» oder «madera dorada».
- „que parecía haber sido hechas“ – Fehlende Numeruskongruenz: «que parecían haber sido hechos/hechas».
- „los antiglos“ – Verstümmeltes Wort: «los antiguos».

**Weiche Fehler (Auswahl)**

- „las ciertas“ – Sinnlose Substantivierung; gemeint evtl. «las luces» oder «las calles».
- „dominado por un bolsillo viejo“ – Sinnfehler: eine «Tasche» mit Wänden, die ein Viertel beherrscht; «bolsillo» wird durchgehend wie ein Gebäude verwendet.
- „que guardarían las historias“ – Tempusbruch: Konditional statt Imperfekt; «que guardaban las historias».
- „un reloj que no conocía al mundo“ – Satz sagt etwas anderes als gemeint; wohl «un reloj que el mundo no conocía».
- „en los años antiguos“ – Unidiomatisch; üblich «en tiempos antiguos» (ebenso «en los años modernos» → «en la época moderna»).
- „cuando el tiempo se volvió“ – Unvollständige bzw. schiefe Formulierung; gemeint etwa «cuando el tiempo dio la vuelta».

## mlx-community/gemma-4-31b-8bit – Note 6,0

[mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) · [Texte](geschichten/es/gemma-4-31b.md)

Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen

**Harte Fehler (Auswahl)**

- Lauf 1 besteht aus einem einzigen Satz, der den Auftrag wiederholt („El cuento debe ser breve, de unas 500 a 600 palabras.“)
- Lauf 2 gibt nur Code-Zeichen (```) aus, bis das Token-Limit erreicht ist
- Lauf 3 liefert gar keinen Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*


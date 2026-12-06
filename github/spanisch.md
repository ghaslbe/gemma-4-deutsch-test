# Spanisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler | 28,2 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 2 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,0 weiche Fehler | 95,9 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 3 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 92,4 | [Texte](geschichten/es/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 4 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 92,4 | [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-4bit.md) |
| 5 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 67,8 | [Texte](geschichten/es/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 6 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,5 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 10,5 | [Texte](geschichten/es/gemma-4-31B-it-MLX-8bit.md) |
| 7 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,7 | Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler | 100,5 | [Texte](geschichten/es/gemma-4-26b-a4b-it-4bit.md) |
| 8 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,3 | Je Geschichte im Schnitt 1,7 harte und 3,3 weiche Fehler | 95,1 | [Texte](geschichten/es/gemma-4-26b-a4b-it-mxfp4.md) |
| 9 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 2,8 | 1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,5 harte und 1,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 4,0 | [Texte](geschichten/es/Phi-4-reasoning-plus-MLX-4bit.md) |
| 10 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | – |  | 61,3 | [Texte](geschichten/es/unsloth--gpt-oss-20b.md) |
| 11 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | – |  | 53,5 | [Texte](geschichten/es/lmstudio-community--gpt-oss-20b.md) |
| 12 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | – |  | 53,5 | [Texte](geschichten/es/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 1,2

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/es/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „Lo más extraño era su peso; era inusualmente pesado“ – Störende Wiederholung desselben Wortstamms im selben Satz («peso … pesado»); besser «Lo más extraño era su peso, inusualmente grande» oder «pesaba mucho más de lo normal».
- „es solo una cáscara; la verdadera magia residía“ – Tempusbruch innerhalb eines Satzes (Präsens «es» neben Imperfekt «residía»); einheitlich «es … reside» oder «era … residía».
- „El mecanismo no era de los engranajes convencionales de latón o acero“ – Schiefe Konstruktion («no era de los engranajes»); idiomatisch «El mecanismo no tenía los engranajes convencionales de latón o acero» bzw. «no estaba hecho de los engranajes convencionales».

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

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 2,8

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/es/Phi-4-reasoning-plus-MLX-4bit.md)

1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,5 harte und 1,0 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 1,5 / 1,0 / 6,0

**Harte Fehler (Auswahl)**

- „Diego desdoblo la carta“ – Fehlender Akzent in der Verbform des indefinido: «Diego desdobló la carta».

**Weiche Fehler (Auswahl)**

- „una pequeña abertura en el costado del reloj se abrió lentamente“ – Redundanz mit demselben Wortstamm («abertura … se abrió»); besser «una pequeña tapa en el costado del reloj se abrió» oder «apareció una pequeña abertura».
- „escrita en letra de su abuelo“ – Unidiomatische Präpositionalfügung; üblich ist «escrita con la letra de su abuelo» oder «de puño y letra de su abuelo».


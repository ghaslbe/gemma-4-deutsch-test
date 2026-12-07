# Deutsch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar. Ob ein Text als unbrauchbar gilt (Note 6,0), entscheidet der Lektor der jeweiligen Sprache; bei FLUNG 8B haben die Lektoren für Deutsch und Italienisch so entschieden, die für Französisch und Spanisch bei ähnlich vielen Fehlern knapp nicht (Note 5,0). Der Schlüssel zählt Fehler je Text, nicht je Wort: Kurze Texte wie die von FLUNG kommen dabei eher zu gut weg. Die Texte wurden in sieben Chargen geprüft. In der letzten Charge (die vier zuletzt über LM Studio gemessenen gemma-4-Modelle) hat der Französisch-Lektor nach eigener Angabe Wortwiederholungen etwas konsequenter angestrichen als zuvor und den fehlenden Bindestrich in „fer blanc“ als harten Fehler gezählt; das kann die Französisch-Noten dieser vier Modelle um einige Zehntel verschlechtert haben.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,5 | Je Geschichte im Schnitt 0,0 harte und 2,3 weiche Fehler | 12,5 | [Texte](geschichten/de/gemma-4-31b-it-mlx@6bit.md) |
| 2 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 1,7 | Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler | 12,2 | [Texte](geschichten/de/gemma-4-31b-it.md) |
| 3 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 5,1 | [Texte](geschichten/de/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md) |
| 4 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,8 | Je Geschichte im Schnitt 1,3 harte und 2,0 weiche Fehler | 84,0 | [Texte](geschichten/de/gemma-4-26b-a4b-it-4bit.md) |
| 5 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 2,0 weiche Fehler | 11,5 | [Texte](geschichten/de/gemma-4-31b-it-mlx@5bit.md) |
| 6 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,8 | Je Geschichte im Schnitt 0,7 harte und 3,0 weiche Fehler | 9,4 | [Texte](geschichten/de/gemma-4-31B-it-MLX-8bit.md) |
| 7 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 2,0 | Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler | 22,6 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 8 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,3 | Je Geschichte im Schnitt 2,0 harte und 2,0 weiche Fehler | 84,6 | [Texte](geschichten/de/gemma-4-26b-a4b-it-mxfp4.md) |
| 9 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 2,3 | Je Geschichte im Schnitt 2,0 harte und 1,7 weiche Fehler | 79,0 | [Texte](geschichten/de/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 10 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 2,3 | Je Geschichte im Schnitt 2,0 harte und 1,7 weiche Fehler | 80,1 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-4bit.md) |
| 11 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 2,3 | Je Geschichte im Schnitt 2,3 harte und 1,7 weiche Fehler | 32,6 | [Texte](geschichten/de/lmstudio-community--gemma-4-26b-a4b-it.md) |
| 12 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 2,3 | Je Geschichte im Schnitt 1,7 harte und 3,0 weiche Fehler; 2 von 3 Texten abgeschnitten | 8,1 | [Texte](geschichten/de/Phi-4-reasoning-plus-MLX-4bit.md) |
| 13 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 2,5 | Je Geschichte im Schnitt 2,7 harte und 2,7 weiche Fehler | 59,4 | [Texte](geschichten/de/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 14 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 2,8 | Je Geschichte im Schnitt 2,0 harte und 5,0 weiche Fehler | 86,6 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 15 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 3,0 | Je Geschichte im Schnitt 2,7 harte und 4,7 weiche Fehler; 1 von 3 Texten abgeschnitten | 56,2 | [Texte](geschichten/de/lmstudio-community--gpt-oss-20b.md) |
| 16 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 4,0 | Je Geschichte im Schnitt 5,0 harte und 8,7 weiche Fehler | 59,8 | [Texte](geschichten/de/unsloth--gpt-oss-20b.md) |
| 17 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 4,2 | Je Geschichte im Schnitt 7,3 harte und 5,3 weiche Fehler | 25,5 | [Texte](geschichten/de/mlx-community--Qwen4-35B-A3B-8bit.md) |
| 18 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 4,8 | Je Geschichte im Schnitt 13,7 harte und 7,0 weiche Fehler | 37,4 | [Texte](geschichten/de/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |
| 19 | [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, liefert Wortsalat | 25,8 | [Texte](geschichten/de/gemma-4-26b-a4b-mxfp4.md) |
| 20 | [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen | 9,5 | [Texte](geschichten/de/gemma-4-31b.md) |
| 21 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 6,0 | Unbrauchbar: kein zusammenhängender Text in der Zielsprache | 3,2 | [Texte](geschichten/de/flung-8b-MLX-8bit.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## lmstudio-community/gemma-4-31B-it-MLX-6bit – Note 1,5

[lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) · [Texte](geschichten/de/gemma-4-31b-it-mlx@6bit.md)

Je Geschichte im Schnitt 0,0 harte und 2,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 1,5

**Weiche Fehler (Auswahl)**

- „In der gegenüberliegenden Straße“ – Schiefe Ortsangabe; gemeint „Auf der gegenüberliegenden Straßenseite“.
- „spürte er eine starke Vibration in seiner Handfläche. Die Uhr in seiner Tasche“ – Widerspruch: Die Vibration ist in der Handfläche, die Uhr aber angeblich in der Tasche.
- „die Stille des Regens war zurückgekehrt“ – Sinnfehler: Regen ist ein Geräusch, keine Stille; gemeint „das Rauschen des Regens war zurückgekehrt“.
- „Sie liefen nicht mehr auf fünf vor zwölf“ – Falsches Verb: Zeiger „stehen“ auf einer Uhrzeit; „Sie standen nicht mehr auf fünf vor zwölf“.
- „als das Licht der Gaslaternen draußen die Scheiben in ein goldenes Licht tauchte“ – Störende Wiederholung von „Licht“ im selben Satz; besser „in einen goldenen Schein tauchte“.
- „ein kleiner, geheimer Fachboden sprang auf“ – Falsche Wortwahl: Ein „Fachboden“ ist ein Regalbrett; gemeint „ein kleines Geheimfach“ bzw. „ein doppelter Boden“.

## mlx-community/gemma-4-31b-it-6bit – Note 1,7

[mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) · [Texte](geschichten/de/gemma-4-31b-it.md)

Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „gegen den harten Kopfsteinpflaster“ – Falsches Genus: „gegen das harte Kopfsteinpflaster“.
- „die Kopfsteinpflaster glänzen ließ“ – Falscher Numerus/Artikel: „das Kopfsteinpflaster glänzen ließ“.
- „Das Sekundenzeiger zuckte“ – Falsches Genus: „Der Sekundenzeiger“.

**Weiche Fehler (Auswahl)**

- „ihre Gesichter gefroren in Momenten der Eile“ – Anglizismus („frozen“); deutsch „erstarrt in Momenten der Eile“.
- „Mit einer vorsichtigen Pinzette drückte er“ – Schiefer Bezug: Nicht die Pinzette ist vorsichtig; „Vorsichtig drückte er mit einer Pinzette“.
- „Doch je länger er die Uhr hielt, desto mehr bemerkte er, dass die silberne Oberfläche der Uhr dunkler wurde“ – Störende Wiederholung von „Uhr“ im selben Satz; „ihre silberne Oberfläche“.
- „schloss sie mit einem schweren Schloss“ – Störende Wiederholung „schloss … Schloss“; besser „sicherte sie mit einem schweren Schloss“.

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 1,7

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/de/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md)

Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 2,0

**Weiche Fehler (Auswahl)**

- „goldene Lichtstrahlen tanzten in den Partikeln, die durch die Ritzen der Dachziegel drangen“ – Sinnfehler durch vertauschte Rollen: Die Staubpartikel tanzen in den Lichtstrahlen, und die Strahlen dringen durch die Ritzen.
- „die kurz zuvor summend um seinen Kopf kreiste“ – Tempus: Vorzeitigkeit („kurz zuvor“) verlangt Plusquamperfekt, „gekreist war“.
- „Doch je öfter er die Uhr benutzte, desto mehr bemerkte er eine winzige Inschrift“ – Sinnfehler: Eine zuvor übersehene Inschrift bemerkt man einmal, nicht „je öfter, desto mehr“; gemeint etwa „Erst nach häufigem Gebrauch bemerkte er …“ oder „desto mehr beschäftigte ihn …“.
- „führte ihn die Vision zu einer lose sitzenden Diele unter dem Fenster. Die Vision des Großvaters deutete“ – Störende Wiederholung von „Vision“ in direkt benachbarten Sätzen; zudem schief, dass eine „Vision“ deutet – besser „Die Erscheinung des Großvaters“ bzw. „Sein Großvater“.
- „Sie hatte ihn nicht in die Vergangenheit geführt, um dort zu bleiben“ – Schiefer Bezug des „um … zu“-Satzes (Subjekt ist die Uhr, bleiben soll aber Elias); richtig „damit er dort blieb“.
- „Die Zeiger waren starr auf elf Minuten vor zwölf gefroren“ – Anglizismus („frozen“); deutsch „waren … erstarrt“ bzw. „standen starr auf …“.

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 1,8

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/de/gemma-4-26b-a4b-it-4bit.md)

Je Geschichte im Schnitt 1,3 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 2,5 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „Herr Kaltмann“ – Kyrillischer Buchstabe „м“ im Namen; richtig „Kaltmann“.
- „um die Sekunden um ihn herum zu manipulieren“ – Falsches Pronomen: Bezug auf das Subjekt verlangt das Reflexivum, „um sich herum“.
- „das Ticken der hunderte Uhren“ – Falsche Form: „der Hunderte von Uhren“ oder „der hundert Uhren“.
- „kein mechanisches Gerämeln“ – Nicht existierendes Wort; gemeint etwa „Geräusch“, „Rasseln“ oder „Surren“.

**Weiche Fehler (Auswahl)**

- „In den folgenden Tagen konnte Elias nicht an die Uhr denken“ – Sinnfehler: Gemeint ist das Gegenteil, etwa „konnte Elias an nichts anderes als die Uhr denken“.
- „Das ferne Grollen des Donners erstarrte zu einem dumpfen Grollen“ – Störende Wiederholung von „Grollen“ im selben Satz.
- „als er das Gesicht der Uhr betrachtete“ – Anglizismus („face of the watch“); deutsch „das Zifferblatt“.
- „mit ungebrochener Geschwindigkeit“ – Falsche Kollokation; gemeint „mit ungebremster Geschwindigkeit“.
- „Es war kein Verstehen, eher ein Gefühl von Erinnerung“ – Schiefer Bezug: Ein Flüstern ist kein „Verstehen“; gemeint etwa „Er verstand keine Worte, es war eher ein Gefühl von Erinnerung“.
- „Ihr Gehäuse war so fein graviert, dass die feinen Linien“ – Störende Wiederholung „fein … feinen“ im selben Satz.

## lmstudio-community/gemma-4-31B-it-MLX-5bit – Note 1,8

[lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) · [Texte](geschichten/de/gemma-4-31b-it-mlx@5bit.md)

Je Geschichte im Schnitt 1,0 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „ein einzelner Tropfen heißem Teelichtwachs“ – Falscher Kasus: „ein einzelner Tropfen heißen Teelichtwachses“ bzw. „heißes Teelichtwachs“.
- „als die Uhr langsam wieder auf drei Minuten vor Mitternacht zusteuerten“ – Fehlende Kongruenz: „die Uhr … zusteuerte“ (oder „die Zeiger … zusteuerten“).
- „ein Paar, das sich in den Augen sah“ – Falscher Kasus in fester Wendung: „sich in die Augen sah“.

**Weiche Fehler (Auswahl)**

- „Ein Regentropfen, der gerade am Fenster herabgeglitten war, blieb mitten in der Luft hängen“ – Sinnfehler: Ein Tropfen, der an der Scheibe herabgleitet, hängt nicht „mitten in der Luft“; gemeint entweder „erstarrte auf der Scheibe“ oder „ein fallender Regentropfen“.
- „die wie Wachsfiguren in ihren Regenschirmen erstarrt waren“ – Falsche Präposition: „unter ihren Regenschirmen“.
- „und schloss sie fest verschlossen“ – Doppelung „schloss … verschlossen“; richtig „und verschloss sie fest“.
- „erinnerte sich Elias an die Worte“ – Falsche Wortwahl: Er hat die Worte eben erst gelesen; gemeint „dachte Elias über die Worte nach“.
- „dass die gesamte Welt stillgestanden war“ – Tempus/Form schief: gemeint „stillstand“ bzw. „zum Stillstand gekommen war“.
- „ein Moment vollkommener Friedfertigkeit“ – Falsche Wortwahl: „Friedfertigkeit“ ist eine Charaktereigenschaft; gemeint „vollkommenen Friedens“.

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,8

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/de/gemma-4-31B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,7 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „Drehe den Kronrad gegen den Uhrzeigersinn“ – Falsches Genus: „das Kronrad“, also „Drehe das Kronrad“ (oder schlicht „die Krone“).
- „Er starrte fasziniert zu, wie“ – „zustarren“ gibt es nicht (Vermischung von „starren“ und „zusehen“); richtig „Er sah fasziniert zu, wie“ oder „Er starrte fasziniert darauf, wie“.

**Weiche Fehler (Auswahl)**

- „das ferne Klingen von Pferdehufen“ – Falsche Kollokation: Hufe „klappern“ auf Kopfsteinpflaster, also „das ferne Klappern von Pferdehufen“.
- „in einem anonymen Lederetui“ – Falsche Wortwahl: „anonym“ passt nicht zu einem Gegenstand; gemeint „unscheinbaren“ bzw. „schlichten Lederetui“.
- „Während er das Gehäuse mit einem weichen Tuch reinigte, bemerkte er eine winzige, fast unsichtbare Kerbe am Rand des Gehäuses“ – Störende Wiederholung von „Gehäuse“ im selben Satz; besser „an dessen Rand“.
- „Du bist spät, Elias“ – Anglizismus („You're late“); deutsch „Du bist spät dran“ bzw. „Du kommst spät“.
- „in einer anonymen Schachtel“ – Falsche Wortwahl: „anonym“ passt nicht zu einem Gegenstand; gemeint „unbeschrifteten“ bzw. „unscheinbaren Schachtel“.
- „die Stillstellung der Zeit“ – Falsche Wortwahl: gemeint ist „den Stillstand der Zeit“.

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 2,0

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „die ihn den Atem raubte“ – Falscher Kasus: „die ihm den Atem raubte“.
- „Jahrzehnte lang“ – Rechtschreibung: ohne Attribut zusammen, „jahrzehntelang“.
- „schien das Licht der Lampe merkwürdig an ihrem Gehäuse zu brechen“ – Fehlendes Reflexivpronomen: Licht „bricht sich“ an etwas, also „sich … zu brechen“.

**Weiche Fehler (Auswahl)**

- „Neugierig, fast unwissend, drückte er“ – Falsche Wortwahl: gemeint ist wohl „fast unbewusst“ bzw. „fast ahnungslos“.
- „Dann tat der junge Mann etwas, das Elias nicht wusste“ – Schiefe Konstruktion: Man „weiß“ keine Handlung; gemeint „etwas, wovon Elias nichts gewusst hatte“ bzw. „was Elias nicht kannte“.
- „Dachfenster des Dachbodens“ – Störende Doppelung „Dach…/Dach…“; „das Dachfenster“ genügt.
- „Elias fuhr mit dem Daumen über das kühle Metall“ – Widerspruch: Unmittelbar zuvor fühlte sich das Metall „ungewöhnlich warm“ an.
- „Das Zifferblatt war kein gewöhnliches Weiß“ – Schiefe Formulierung; gemeint „Das Zifferblatt war nicht einfach weiß“ bzw. „hatte kein gewöhnliches Weiß“.
- „die silberne Uhr fest in seiner Hand gepresst“ – Schiefe Konstruktion: „fest in die Hand gepresst“ oder „fest in seiner Hand“ / „fest umklammert“.

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 2,3

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/de/gemma-4-26b-a4b-it-mxfp4.md)

Je Geschichte im Schnitt 2,0 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 3,0 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „Anstatt des vertrauten Klicken der Zahnräder“ – Fehlende Genitivendung: „des vertrauten Klickens“.
- „mit dichten Efeu bedeckt“ – Falsche Adjektivendung: „mit dichtem Efeu“.
- „in dem er würde sterben“ – Falsche Wortstellung im Nebensatz: „in dem er sterben würde“.
- „einem alten Tagebuch seines Großvaters, den er nach dessen Tod geerbt hatte“ – Falsches Relativpronomen: Bezug ist „Tagebuch“, also „das er nach dessen Tod geerbt hatte“.
- „einer Mischlich aus Neugier und Unbehagen“ – Nicht existierendes Wort; richtig „Mischung“.
- „auf den nächstenjenigen, der bereit war“ – Nicht existierendes Wort; richtig „auf den Nächsten, der bereit war“ bzw. „auf denjenigen“.

**Weiche Fehler (Auswahl)**

- „Jedes Buch hatte seinen Platz, jede Teetasse ihren festen Platz“ – Störende Wiederholung von „Platz“ im selben Satz.
- „obwohl draußen vor wenigen Sekunden noch grauer Regen niederging“ – Tempus: Vorzeitigkeit verlangt Plusquamperfekt, „niedergegangen war“.
- „das lachend durch den Regen rennt“ – Tempusbruch ins Präsens; richtig „rannte“.
- „Die Stille war zurück, der Regen klopfte wieder gegen das Glas“ – Sinnfehler: Die Stille herrschte gerade in der Zwischenwelt; mit der Rückkehr kommen die Geräusche zurück, nicht die Stille.
- „Das Ticken, das er zuvor nur als Gefühl wahrgenommen hatte“ – Sinnfehler/Widerspruch: Zuvor hieß es ausdrücklich „Die Uhr tickte nicht“; gemeint ist „das Pulsieren“.
- „Er stellte sie zurück in die Holzkiste“ – Falsches Verb für eine Taschenuhr: „legte sie zurück“.

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 2,3

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Je Geschichte im Schnitt 2,0 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 1,5 / 3,0 / 2,5

**Harte Fehler (Auswahl)**

- „Sie war schwer in der Hand zu liegen“ – Falsche Verbkonstruktion; richtig „Sie lag schwer in der Hand“.
- „das sich direkt in seinem Handgelenk zu übertragen schien“ – Falsche Präposition/Kasus: „sich auf sein Handgelenk zu übertragen schien“.
- „nach einem unsichtbaren Rhythmus tannten“ – Nicht existierende Verbform; richtig „tanzen“.
- „beobachtte die Uhr“ – Tippfehler: „beobachtete“.
- „Elias blickte auf die Wanduhr hinter ihm“ – Falsches Pronomen: Bezug auf das Subjekt verlangt das Reflexivum, „hinter sich“.
- „in seinem Gedächängen existierte“ – Nicht existierendes Wort; gemeint wohl „in seinem Gedächtnis“ bzw. „in seinen Gedanken“.

**Weiche Fehler (Auswahl)**

- „Er hatte sie bereits mehrfach versucht, aufzuziehen“ – Schiefe Wortstellung: Das Objekt gehört in den Infinitivsatz; richtig: „Er hatte bereits mehrfach versucht, sie aufzuziehen“.
- „Das Prasseln des Regens gegen die Fensterscheiben blieb mitten im Fall stehen“ – Sinnfehler: Ein Geräusch (Prasseln) kann nicht „im Fall stehen bleiben“; gemeint ist der Regen bzw. die Tropfen, das Prasseln könnte nur verstummen.
- „verholzten Möbelstücken“ – Falsche Wortwahl: „verholzt“ ist ein botanischer Begriff; gemeint etwa „wurmstichigen/morschen Möbelstücken“.
- „Der Staub in der Luft erstarrte plötzlich und blieb wie Diamanten in der Luft stehen“ – Störende Wiederholung von „in der Luft“ im selben Satz.
- „Julian nahm einen mutigen Schritt nach vorne“ – Anglizismus („took a step“); deutsch „machte/tat einen mutigen Schritt“.

*Texte wortgleich mit gemma-4-26B-A4B-it-qat-4bit (gleiche Gewichte); Bewertung übernommen.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 2,3

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-4bit.md)

Je Geschichte im Schnitt 2,0 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 1,5 / 3,0 / 2,5

**Harte Fehler (Auswahl)**

- „Sie war schwer in der Hand zu liegen“ – Falsche Verbkonstruktion; richtig „Sie lag schwer in der Hand“.
- „das sich direkt in seinem Handgelenk zu übertragen schien“ – Falsche Präposition/Kasus: „sich auf sein Handgelenk zu übertragen schien“.
- „nach einem unsichtbaren Rhythmus tannten“ – Nicht existierende Verbform; richtig „tanzen“.
- „beobachtte die Uhr“ – Tippfehler: „beobachtete“.
- „Elias blickte auf die Wanduhr hinter ihm“ – Falsches Pronomen: Bezug auf das Subjekt verlangt das Reflexivum, „hinter sich“.
- „in seinem Gedächängen existierte“ – Nicht existierendes Wort; gemeint wohl „in seinem Gedächtnis“ bzw. „in seinen Gedanken“.

**Weiche Fehler (Auswahl)**

- „Er hatte sie bereits mehrfach versucht, aufzuziehen“ – Schiefe Wortstellung: Das Objekt gehört in den Infinitivsatz; richtig: „Er hatte bereits mehrfach versucht, sie aufzuziehen“.
- „Das Prasseln des Regens gegen die Fensterscheiben blieb mitten im Fall stehen“ – Sinnfehler: Ein Geräusch (Prasseln) kann nicht „im Fall stehen bleiben“; gemeint ist der Regen bzw. die Tropfen, das Prasseln könnte nur verstummen.
- „verholzten Möbelstücken“ – Falsche Wortwahl: „verholzt“ ist ein botanischer Begriff; gemeint etwa „wurmstichigen/morschen Möbelstücken“.
- „Der Staub in der Luft erstarrte plötzlich und blieb wie Diamanten in der Luft stehen“ – Störende Wiederholung von „in der Luft“ im selben Satz.
- „Julian nahm einen mutigen Schritt nach vorne“ – Anglizismus („took a step“); deutsch „machte/tat einen mutigen Schritt“.

## lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M) – Note 2,3

[lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) · [Texte](geschichten/de/lmstudio-community--gemma-4-26b-a4b-it.md)

Je Geschichte im Schnitt 2,3 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 2,5 / 2,5 / 2,0

**Harte Fehler (Auswahl)**

- „Das Geheimnis der silberlichen Taschenuhr“ – Nicht existierendes Wort im Titel; „silbernen“.
- „Seit seinem Großvater verstorben war“ – Falscher Kasus: „Seit“ ist hier Konjunktion, also „Seit sein Großvater verstorben war“.
- „das Erbe seines Großvorgängers“ – Nicht existierendes Wort; gemeint „seines Großvaters“ bzw. „seines Vorgängers“.
- „Das Geheimnis der silberlichen Taschenuhr“ – Nicht existierendes Wort im Titel; „silbernen“.
- „sie mit Bedacht zu vergehen zu lassen“ – Überzähliges „zu“: „sie mit Bedacht vergehen zu lassen“.
- „den gewohtes Takt“ – Tippfehler und falsche Endung: „den gewohnten Takt“.
- „das moderne elektrisches Licht“ – Falsche Adjektivendung: „das moderne elektrische Licht“.

**Weiche Fehler (Auswahl)**

- „Sie war schwerer, als er sich erinnert hatte“ – Englisch gefärbt („heavier than he remembered“); idiomatisch „als er sie in Erinnerung hatte“.
- „dass er nicht nur ein Handwerk erbt“ – Tempusbruch ins Präsens; „geerbt hatte“.
- „Die Lichtstrahlen, die eben noch tanzten“ – Tempus: Vorzeitigkeit („eben noch“) verlangt Plusquamperfekt, „getanzt hatten“.
- „eine Welt vollkommener Perfektion“ – Pleonasmus: „vollkommen“ und „Perfektion“ sagen dasselbe; besser „eine Welt der Vollkommenheit“.
- „mit einem lauten Klirren fiel der Wassertropfen auf den Boden“ – Falsche Wortwahl: Ein Wassertropfen „klirrt“ nicht; gemeint etwa „mit einem leisen Platschen“.

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 2,3

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/de/Phi-4-reasoning-plus-MLX-4bit.md)

Je Geschichte im Schnitt 1,7 harte und 3,0 weiche Fehler; 2 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 2,0 / 3,0 / 2,0

**Harte Fehler (Auswahl)**

- „des bayrischen Waldes“ – Eigenname falsch geschrieben: „des Bayerischen Waldes“.
- „gelang es ihm schließlich: ein kleiner Schlitz öffnete sich“ – Rechtschreibung: Nach Doppelpunkt wird ein vollständiger Satz großgeschrieben, also „Ein kleiner Schlitz …“.
- „schlagen ließ: einen funkelnden Edelstein“ – Falscher Kasus: Die Apposition bezieht sich auf „Inhalt“ (Nominativ), also „ein funkelnder Edelstein“.
- „den Legenden zufolge der“ – Fehlendes bzw. falsches Relativpronomen: „der Legenden zufolge der … war“ bzw. „der den Legenden zufolge der … war“.
- „doch alle wussten: in dieser Uhr verbarg sich ein Geheimnis“ – Rechtschreibung: Nach Doppelpunkt wird ein vollständiger Satz großgeschrieben, also „In dieser Uhr …“ (derselbe Fehler noch bei „ein sanftes Leuchten umgab“ und „ein verrückter Uhrmacher hatte“).

**Weiche Fehler (Auswahl)**

- „Mann namens Herr Kranz“ – Schief: Nach „namens“ steht der bloße Name, also „ein Mann namens Kranz“ oder „der Inhaber, Herr Kranz“.
- „doch ein inneres Gefühl zog ihn unwiderstehlich an“ – Schiefe Wendung: Nicht das Gefühl zieht ihn an, sondern die Uhr; gemeint etwa „doch etwas zog ihn unwiderstehlich zu der Uhr hin“.
- „Er ging in den Dachboden“ – Falsche Präposition: „auf den Dachboden“.
- „zu einem verborgenen Versteck“ – Pleonasmus: Ein Versteck ist per se verborgen; besser „zu einem Versteck“ oder „zu einem geheimen Raum“.
- „sollte dieser Brief deine Augen erblicken“ – Sinnfehler: Subjekt und Objekt vertauscht; gemeint „sollten deine Augen diesen Brief erblicken“.
- „kehrte Maximilian zurück ins Leben, bereit, das Erbe seines Urgroßvaters anzunehmen und das Herrenhaus wieder zum Leben zu erwecken“ – Störende Wiederholung von „Leben“ im selben Satz; „zurück ins Leben kehren“ ist zudem schief, da er nicht tot war.

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 2,5

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-MLX-8bit.md)

Je Geschichte im Schnitt 2,7 harte und 2,7 weiche Fehler

Einzelnoten der Läufe: 3,0 / 2,0 / 2,5

**Harte Fehler (Auswahl)**

- „der unaufhaltsamen vergehenden Zeit“ – Falsche Endung: Adverbial gebraucht muss es „der unaufhaltsam vergehenden Zeit“ heißen.
- „eine Frau in einen tiefblauen Mantel“ – Falscher Kasus: Dativ nötig, „in einem tiefblauen Mantel“.
- „aus weißem Emaille“ – Falsches Genus: „die Emaille“ (oder „das Email“); richtig „aus weißer Emaille“ bzw. „aus weißem Email“.
- „widersetzte jeder Logik“ – Fehlendes Reflexivpronomen: „widersetzte sich jeder Logik“ (oder „widersprach jeder Logik“).
- „über das weiße Emaille legten“ – Falsches Genus: „die weiße Emaille“ (oder „das weiße Email“).
- „Wer versuchte, in der Vergangenheit festzuhalten“ – Fehlendes Objekt/falsche Konstruktion: „sich an der Vergangenheit festzuhalten“ oder „die Vergangenheit festzuhalten“.
- „nach dem Rhythmus ihres Ticksens“ – Tippfehler: „Tickens“.
- „Das Ticken der hunderten Uhren“ – Falsche Form des Zahlworts: „der Hunderte von Uhren“ oder „der hundert Uhren“.

**Weiche Fehler (Auswahl)**

- „keinen Spiralfederbalancier“ – Kein gebräuchliches deutsches Wort; „Balancier“ ist zudem nur ein anderes Wort für die eben genannte Unruh. Besser: „keine Unruh, keine Spiralfeder“.
- „wie sie in Zeitlupe geformt schien“ – Schiefe Formulierung, Sinn unklar; gemeint wohl „wie sie sich wie in Zeitlupe bewegte“.
- „Er verbrachte, was sich wie Stunden anfühlte, in diesem einen“ – Lehnübersetzung aus dem Englischen („spent what felt like hours“); idiomatisch: „Er verharrte gefühlt stundenlang in …“.
- „doch er war nicht der kranke, gebrechliche Mann gewesen, den Julian zuletzt gesehen hatte“ – Tempusfehler: Das Plusquamperfekt ist hier falsch; richtig „doch er war nicht der kranke, gebrechliche Mann, den …“.
- „Eine Stille, so absolut und schwer, legte sich über den Raum, dass Elias“ – Englisch geprägter Satzbau; idiomatisch: „Eine so absolute und schwere Stille legte sich über den Raum, dass …“.
- „auf einem Balkon, der über ein Meer aus Wolken blickte“ – Calque von „overlooking“: Ein Balkon blickt nicht; besser „von dem aus man über ein Wolkenmeer blickte“.

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 2,8

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Je Geschichte im Schnitt 2,0 harte und 5,0 weiche Fehler

Einzelnoten der Läufe: 2,5 / 3,0 / 3,0

**Harte Fehler (Auswahl)**

- „seiner Schreibtlampe“ – Tippfehler: „Schreibtischlampe“.
- „Als er den Verschluss mit dem Fingernagel aufsprang“ – „aufspringen“ ist intransitiv; richtig „aufspringen ließ“ oder „aufdrückte“.
- „zu einem donnernden Grollen anschwang“ – Falsche Verbform: Präteritum von „anschwellen“ ist „anschwoll“.
- „die wie wirkende Ranken über das Metall wucherten“ – Sinnloses bzw. überzähliges Wort „wirkende“; richtig etwa „die wie Ranken über das Metall wucherten“.
- „aus alten Fotografen seines Großvaters“ – Falsches Wort: „Fotografien“ (Fotografen sind Personen).
- „frisch gemäuchtem Gras“ – Nicht existierende Form; richtig „frisch gemähtem Gras“.

**Weiche Fehler (Auswahl)**

- „Elias verbrachte, was sich wie Stunden anfühlte, im Gespräch“ – Lehnübersetzung aus dem Englischen („spent what felt like hours“); idiomatisch „Gefühlt stundenlang sprach Elias mit …“.
- „ein Geschenk, das er nur richtig zu lesen wusste“ – Sinnfehler/schiefe Wendung: gemeint „das er nur richtig zu lesen lernen musste“; ein Geschenk „liest“ man zudem nicht.
- „Zwischen zerfurchten Büchern“ – Falsche Kollokation: „zerfurcht“ sagt man von Gesichtern oder Böden; gemeint „zerfledderten/abgegriffenen Büchern“.
- „Elias setzte die Uhr in die Handfläche“ – Falsches Verb: „legte die Uhr in die Handfläche“.
- „für eine Alterskrankheit des alten Mannes gehalten“ – Falsche Wortwahl: gemeint ist „Altersmarotte/Schrulle“; zudem Doppelung „Alters…/alten“.
- „drückte vorsichtig auf den Drücker der Uhr“ – Störende Wiederholung „drückte … Drücker“.

## lmstudio-community/gpt-oss-20b-GGUF (MXFP4) – Note 3,0

[lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) · [Texte](geschichten/de/lmstudio-community--gpt-oss-20b.md)

Je Geschichte im Schnitt 2,7 harte und 4,7 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 3,0 / 3,0 / 3,0

**Harte Fehler (Auswahl)**

- „in ihrer Großmutter’s Schublade“ – Englischer Apostroph-Genitiv und falsche Fügung; richtig „in der Schublade ihrer Großmutter“.
- „das filigrane Gravur eines Walfisches“ – Falsches Genus: „die filigrane Gravur“.
- „dem leisen Ticken eines Taschengeldes“ – Falsches Wort: gemeint ist „einer Taschenuhr“.
- „die immer an ihrer Nase herunterrutschte“ – Falsches Possessivpronomen: Bezug ist der Herr, also „seiner Nase“ (idiomatisch „die ihm immer von der Nase rutschte“).
- „damit niemand sie stahlen“ – Falsche Verbform: „damit niemand sie stahl“ bzw. „stehlen konnte“.
- „von der neugierigen Neffe Anna“ – Falsches Wort/Genus: „Neffe“ ist männlich; gemeint „von der neugierigen Nichte Anna“ (bzw. Enkelin).
- „Sie drehte den Krone vorsichtig“ – Falsches Genus: „die Krone“.
- „Wenn du die Zeit zurückkehrst“ – Falsches Verb: „zurückkehren“ ist intransitiv; richtig „zurückdrehst“.

**Weiche Fehler (Auswahl)**

- „einen leichten Klang, wenn man sie sanft an der Seite klopfte“ – Schiefe Konstruktion: Eine Uhr „trägt“ keinen Klang, und man klopft „an die Seite“; gemeint „und gab einen leisen Klang von sich, wenn man sanft an ihre Seite klopfte“.
- „fiel die Schublade plötzlich auf“ – Falsches Verb: gemeint „sprang die Schublade plötzlich auf“ (oder „fiel ihr die Schublade auf“).
- „der das Rätsel lüftet“ – Falsche Kollokation: Ein Rätsel „löst“ man, ein Geheimnis „lüftet“ man.
- „Als die Sonne im Kellerlicht verblasste“ – Sinnfehler: Die Sonne verblasst nicht „im Kellerlicht“; gemeint etwa „Als das Licht im Keller verblasste“.
- „mit einem filigranen Federstand“ – „Federstand“ ist kein Uhrenbegriff bzw. kein gebräuchliches Wort (kehrt später wieder); gemeint wohl „Federwerk“ oder „Krone“.
- „Der Uhrzeitmesser“ – Pleonastische Wortbildung; „Der Zeitmesser“.

## unsloth/gpt-oss-20b-GGUF (Q4_K_S) – Note 4,0

[unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) · [Texte](geschichten/de/unsloth--gpt-oss-20b.md)

Je Geschichte im Schnitt 5,0 harte und 8,7 weiche Fehler

Einzelnoten der Läufe: 4,0 / 4,0 / 4,0

**Harte Fehler (Auswahl)**

- „ein kleiner, unbemerkt, mechanischer Zahnradkomplex“ – Fehlende Adjektivendung: „unbemerkter“ (besser ganz umformulieren, z. B. „ein kleines, verborgenes Räderwerk“).
- „Ein leises Klicken erklingte“ – Falsche Verbform: Präteritum von „erklingen“ ist „erklang“.
- „das zwischen den Zeiten öffnete“ – Fehlendes Reflexivpronomen: „das sich zwischen den Zeiten öffnete“.
- „sondern das Schlüssel zu einer verlorenen Welt“ – Falsches Genus: „der Schlüssel“.
- „während der Herbstlaub in goldenen Tönen glühte“ – Falsches Genus: „das Herbstlaub“.
- „fast unzerstörlich glänzte“ – Nicht existierendes Wort; es gibt nur „unzerstörbar“ (hier zudem unpassend, gemeint wohl „makellos“).
- „Emma konnte kaum glauben: Sie hatte“ – Fehlendes Objekt: „Emma konnte es kaum glauben“.
- „Die Worte hallten wie Echo im Wind“ – Fehlender Artikel: „wie ein Echo im Wind“.

**Weiche Fehler (Auswahl)**

- „In einer verstaubten Antikladenhalle“ – Ungebräuchliche Wortbildung; gemeint „in einem verstaubten Antiquitätenladen“.
- „von unermessbarer Bedeutung“ – Falsche Wortbildung; idiomatisch „von unermesslicher Bedeutung“.
- „als alle bekannten Silberstäbe“ – Sinnwidriger Vergleich: Eine Uhr wird nicht mit „Silberstäben“ verglichen; gemeint etwa „als alles Silber, das er kannte“.
- „Plötzlich öffnete sich ein winziger Schalter“ – Schiefe Wortwahl: Ein Schalter öffnet sich nicht; gemeint „eine winzige Klappe/Öffnung“.
- „ließ die Tür hinter sich schließen“ – Unidiomatisch; „schloss die Tür hinter sich“ oder „ließ die Tür hinter sich zufallen“.
- „Dort drang die Uhr an“ – Sinnloses Verb an dieser Stelle; gemeint wohl „Dort begann die Uhr zu leuchten/zu reagieren“.

## mlx-community/Qwen4-35B-A3B-8bit – Note 4,2

[mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) · [Texte](geschichten/de/mlx-community--Qwen4-35B-A3B-8bit.md)

Je Geschichte im Schnitt 7,3 harte und 5,3 weiche Fehler

Einzelnoten der Läufe: 4,5 / 4,0 / 4,0

**Harte Fehler (Auswahl)**

- „eine Zinnbuchse“ – Falsches Wort bzw. fehlender Umlaut (zweimal): „Buchse“ ist eine Steckverbindung; gemeint „Zinnbüchse“ bzw. „Zinndose“.
- „Der Zeiger stood erstarrt“ – Englisches Wort im Text; „stand erstarrt“.
- „Die Uhr hatte ihr Großvater gehört“ – Falscher Kasus: „ihrem Großvater gehört“.
- „Als sie their grandmother davon erzählte“ – Englische Wörter im Text; „ihrer Großmutter“.
- „sah Mara an wie einen Fremden“ – Falsches Genus: Mara ist weiblich, also „wie eine Fremde“.
- „den nossoigen“ – Nicht existierendes Wort; Sinn nicht erschließbar.
- „Dann ein zweites“ – Fehlende Kongruenz: Bezug ist „ein Tick“ (maskulin), also „Dann ein zweiter“.
- „Dann einanderfolgend“ – Nicht existierendes Wort; „aufeinanderfolgend“ bzw. „dann eines nach dem anderen“.

**Weiche Fehler (Auswahl)**

- „ein Büschel vergilbtes Packpapier“ – Falsche Kollokation: Papier bildet kein „Büschel“; gemeint „ein Knäuel“ bzw. „ein Bausch“.
- „Damit hast du dir Geld verdient, Kind“ – Sinn im Zusammenhang nicht erschließbar; der Satz passt nicht zur Situation.
- „wiegte das Gehäuse“ – Falsche Verbform für „abwägen“: „wog das Gehäuse in der Hand“ („wiegte“ hieße „schaukelte“).
- „Sie entfaltete sich nur mit Zangen“ – Schiefe Konstruktion: Eine Papierrolle „entfaltet sich“ nicht mit Zangen; gemeint „Sie ließ sich nur mit Pinzetten entrollen“.
- „Dann sagten sie dir noch etwas?“ – Sinn und Bezug von „sie“ unklar; gemeint wohl „Dann hat man dir sonst nichts erzählt?“.
- „das Glas war verkratzt, der Rahmen voller Kratzer“ – Störende Wiederholung „verkratzt … Kratzer“ im selben Satz.

## DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) – Note 4,8

DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) · [Texte](geschichten/de/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md)

Je Geschichte im Schnitt 13,7 harte und 7,0 weiche Fehler

Einzelnoten der Läufe: 4,5 / 5,0 / 5,0

**Harte Fehler (Auswahl)**

- „die silbrenne Taschenuhr“ – Nicht existierendes Wort (mehrfach); „silberne“.
- „ihrer Großmutterin“ – Nicht existierendes Wort (durchgehend); „Großmutter“.
- „Die Taschenuhr drehte langsam in die Richtung“ – Fehlendes Reflexivpronomen: „drehte sich langsam“.
- „an den Ohrläufer“ – Nicht existierendes Wort; Sinn unklar.
- „des alten Kronleuchtes“ – Falsche Form: „des alten Kronleuchters“.
- „das Silbernengarten Taschenuhr“ – Wortsalat: nicht existierendes „Silbernengarten“ und falsches Genus; gemeint „die silberne Taschenuhr“.
- „mit einem seltschen Hinweis“ – Nicht existierendes Wort (ebenso „seltsche Leichtigkeit“); „seltsamen“.
- „in ein verborgener Raum“ – Falscher Kasus: „in einen verborgenen Raum“.

**Weiche Fehler (Auswahl)**

- „im Nachlass ihres Todes“ – Sinnwidrige Fügung; gemeint „in ihrem Nachlass“ bzw. „nach ihrem Tod“ (dem Relativsatz fehlt zudem ein klares Subjekt/Objekt).
- „wirklich zu besitzen hatte“ – Sinnfehler: „zu besitzen hatte“ heißt „besitzen musste“; gemeint „besitzen durfte/sollte“.
- „im Dachboden“ – Falsche Präposition: „auf dem Dachboden“.
- „Sie setzte die Taschenuhr auf ihr Handgelenk“ – Falsches Verb (und sachlich schief für eine Taschenuhr): „legte … an“ bzw. „nahm … in die Hand“.
- „Der Klang der silbernnen Taschenuhr klang“ – Störende Wiederholung „Klang … klang“.
- „wieder zurück in der Vergangenheit“ – Doppelung „wieder zurück“ und schiefe Fügung mit „fand sich … wieder“.

## mlx-community/gemma-4-26b-a4b-mxfp4 – Note 6,0

[mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) · [Texte](geschichten/de/gemma-4-26b-a4b-mxfp4.md)

Unbrauchbar: Basismodell ohne „-it“, liefert Wortsalat

**Harte Fehler (Auswahl)**

- Wiederholt zuerst die Anweisung in Varianten und endet dann in einer Endlosschleife („KERN_WAT_WAT_WAT…“)
- Keine Geschichte, kein zusammenhängender deutscher Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*

## mlx-community/gemma-4-31b-8bit – Note 6,0

[mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) · [Texte](geschichten/de/gemma-4-31b.md)

Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen

**Harte Fehler (Auswahl)**

- Lauf 1 wiederholt den Auftrag bis zum Token-Limit („Die Geschichte soll auf Deutsch sein. Gib nur die Geschichte aus …“)
- Lauf 2 hängt in einer Schleife („eine neue Herausforderung, die eine neue Herausforderung …“)
- Lauf 3 liefert gar keinen Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*

## Xylolabs/flung-8b-MLX-8bit – Note 6,0

[Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) · [Texte](geschichten/de/flung-8b-MLX-8bit.md)

Unbrauchbar: kein zusammenhängender Text in der Zielsprache

Einzelnoten der Läufe: 6,0 / 6,0 / 6,0

**Harte Fehler (Auswahl)**

- „In einem malerigen Ortsgebiet“ – Nicht existierendes Wort „malerigen“; „malerischen“.
- „den alten Walden“ – Nicht existierende Form; „den alten Wäldern“.
- „existiert es“ – Überzähliges „es“ nach vorangestellter Ortsangabe: „existiert ein …“.
- „ein einzigartiges Ort, der“ – Falsches Genus: „ein einzigartiger Ort“.
- „der dem Namen der Silbernen Taschenuhr benannt wird“ – Falsche Konstruktion: „der nach der silbernen Taschenuhr benannt ist“ bzw. „der den Namen … trägt“.
- „langelzige“ – Nicht existierendes Wort; gemeint wohl „lange“.
- „die es kennen erkennen“ – Zerbrochener Relativsatz: Prädikat passt nicht (gemeint „das nur diejenigen erkennen, die es kennen“).
- „dass der Taschenuhr“ – Falsches Genus (mehrfach, auch „den Taschenuhr“): „die Taschenuhr“.

**Weiche Fehler (Auswahl)**

- „in diesem Ort hier leben“ – Redundante Doppelung „in diesem Ort hier“.
- „es prägt“ – Sinnwidrige Verbwahl und unklarer Bezug; gemeint wohl „sie hat/trägt“.
- „die aus der Vergangenheit verstanden sind“ – Sinnlose Fügung; gemeint wohl „die aus der Vergangenheit stammen“.
- „fliegen“ – Sinnfehler: Ein Wald „fliegt“ nicht zwischen Wäldern; gemeint wohl „liegt“.
- „die bereits in den vergangenen Jahren berührt waren“ – Sinn unklar: „berührt waren“ ergibt hier keine Aussage.
- „entdeckte, die es ermöglicht“ – Tempusbruch ins Präsens; „ermöglichte“.


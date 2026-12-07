# Italienisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar. Ob ein Text als unbrauchbar gilt (Note 6,0), entscheidet der Lektor der jeweiligen Sprache; bei FLUNG 8B haben die Lektoren für Deutsch und Italienisch so entschieden, die für Französisch und Spanisch bei ähnlich vielen Fehlern knapp nicht (Note 5,0). Der Schlüssel zählt Fehler je Text, nicht je Wort: Kurze Texte wie die von FLUNG kommen dabei eher zu gut weg. Die Texte wurden in sieben Chargen geprüft. In der letzten Charge (die vier zuletzt über LM Studio gemessenen gemma-4-Modelle) hat der Französisch-Lektor nach eigener Angabe Wortwiederholungen etwas konsequenter angestrichen als zuvor und den fehlenden Bindestrich in „fer blanc“ als harten Fehler gezählt; das kann die Französisch-Noten dieser vier Modelle um einige Zehntel verschlechtert haben.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler | 11,6 | [Texte](geschichten/it/gemma-4-31b-it.md) |
| 2 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 4,6 | [Texte](geschichten/it/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md) |
| 3 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,7 weiche Fehler | 55,1 | [Texte](geschichten/it/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 4 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,3 | Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler | 24,3 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 5 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 2,0 weiche Fehler | 8,6 | [Texte](geschichten/it/gemma-4-31B-it-MLX-8bit.md) |
| 6 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 1,5 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 11,0 | [Texte](geschichten/it/gemma-4-31b-it-mlx@5bit.md) |
| 7 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,5 | Je Geschichte im Schnitt 1,0 harte und 1,0 weiche Fehler | 10,3 | [Texte](geschichten/it/gemma-4-31b-it-mlx@6bit.md) |
| 8 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler | 82,6 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 9 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 8,0 | [Texte](geschichten/it/Phi-4-reasoning-plus-MLX-4bit.md) |
| 10 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 1,7 weiche Fehler | 76,8 | [Texte](geschichten/it/gemma-4-26b-a4b-it-mxfp4.md) |
| 11 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler | 77,8 | [Texte](geschichten/it/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 12 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler | 77,8 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-4bit.md) |
| 13 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 1,8 | Je Geschichte im Schnitt 1,3 harte und 1,3 weiche Fehler | 31,6 | [Texte](geschichten/it/lmstudio-community--gemma-4-26b-a4b-it.md) |
| 14 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 2,0 | Je Geschichte im Schnitt 1,3 harte und 1,7 weiche Fehler | 80,6 | [Texte](geschichten/it/gemma-4-26b-a4b-it-4bit.md) |
| 15 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 2,8 | Je Geschichte im Schnitt 2,3 harte und 5,3 weiche Fehler | 60,5 | [Texte](geschichten/it/unsloth--gpt-oss-20b.md) |
| 16 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 3,3 | Je Geschichte im Schnitt 5,0 harte und 4,0 weiche Fehler | 25,7 | [Texte](geschichten/it/mlx-community--Qwen4-35B-A3B-8bit.md) |
| 17 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 4,0 | Je Geschichte im Schnitt 5,7 harte und 6,7 weiche Fehler | 27,0 | [Texte](geschichten/it/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |
| 18 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 4,3 | 1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 5,5 harte und 4,5 weiche Fehler | 50,7 | [Texte](geschichten/it/lmstudio-community--gpt-oss-20b.md) |
| 19 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 6,0 | Unbrauchbar: kein zusammenhängender Text in der Zielsprache | 3,1 | [Texte](geschichten/it/flung-8b-MLX-8bit.md) |
| 20 | [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) | – | Nicht benotet: Basismodell ohne „-it“, nur 1 von 3 Läufen ergab eine Geschichte | 0,0 | [Texte](geschichten/it/gemma-4-31b.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## mlx-community/gemma-4-31b-it-6bit – Note 1,2

[mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) · [Texte](geschichten/it/gemma-4-31b-it.md)

Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „sfocando in un cerchio“ – Calque von «blurring into»: «sfocare» ist transitiv; idiomatisch «confondendosi in un cerchio d'argento».
- „stava concentrato su“ – Unüblicher (regionaler) Gebrauch von «stare»; standardsprachlich «era concentrato su».
- „io sono nel futuro“ – Sinnfehler: Er befindet sich in der Vergangenheit; gemeint «io vengo dal futuro».

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 1,2

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/it/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 1,5

**Weiche Fehler (Auswahl)**

- „quelli che portavamo nel cuore“ – Perspektivbruch: plötzliche 1. Person Plural in einer Erzählung in der 3. Person; besser «quelli che si portano nel cuore» / «che portava nel cuore».
- „tra le assi del legno“ – Schiefe Artikelsetzung; idiomatisch «tra le assi di legno» bzw. «tra le assi del pavimento».
- „attico di suo nonno“ – Falscher Freund von engl. «attic»: «attico» ist eine Penthouse-Wohnung; gemeint «soffitta» (Staub, Dachziegel, Truhen).
- „assoluta immobilità“ – Störende Wiederholung im selben Satz nach «un passero immobile nel volo» (zudem kurz zuvor «lancette … immobili»).

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 1,3

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/it/gemma-4-26B-A4B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „un taschino d’argento massiccio“ – Falsche Wortwahl: «taschino» bedeutet (Westen-)Tasche, nicht Taschenuhr; korrekt «un orologio da taschino d'argento massiccio».
- „lo aveva scosso con una strana urgenza“ – Schiefe Wortwahl als Redeeinleitung: «scosso» (geschüttelt) statt «ammonito/avvertito».
- „Cercò il piccolo pulsante laterale, ma non accadde nulla“ – Sinnfehler: «Cercò» (suchte) passt nicht zu «non accadde nulla»; gemeint «Premette il piccolo pulsante».
- „secco come lo schiocco di un ramo secco“ – Störende Wortwiederholung «secco … secco» im selben Satz.
- „Sullo schermo di vetro“ – Falsche Wortwahl: «schermo» (Bildschirm) für das Uhrglas; korrekt «Sul vetro del quadrante».

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 1,3

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „consegnatagliela“ – Überzähliges Objektpronomen am Partizip, das sich bereits auf «scatolina» bezieht; korrekt «consegnatagli con un sussurro».
- „le lancelle immobili“ – Tippfehler/nicht existierendes Wort; korrekt «le lancette immobili».

**Weiche Fehler (Auswahl)**

- „attico della villa dei Valeri“ – Falscher Freund von engl. «attic»: «attico» ist eine Penthouse-Wohnung; gemeint «soffitta» (ebenso am Schluss «uscì dall'attico»).
- „Il soffitto polveroso della soffitta“ – Störender Gleichklang/Wortwiederholung «soffitto … soffitta» unmittelbar nebeneinander; besser «Il tetto polveroso sopra di lui» o. Ä.

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,3

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/it/gemma-4-31B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 2,0

**Weiche Fehler (Auswahl)**

- „il rumore della pioggia tornò a battere contro i vetri“ – Schiefe Subjekt-Verb-Verbindung: Nicht das Geräusch, sondern der Regen schlägt gegen die Scheiben; besser «la pioggia tornò a battere contro i vetri».
- „Enea rimase in silenzio, osservando l'uomo che era stato il suo eroe silenzioso“ – Störende Wortwiederholung «silenzio … silenzioso» im selben Satz; besser z. B. «il suo eroe taciturno».
- „con l’angolo dell’occhio“ – Calque von engl. «out of the corner of the eye»; idiomatisch «con la coda dell'occhio».
- „era stato ereditato da suo nonno“ – Sinnfehler: Im Passiv ist der Großvater der Erbende; gemeint «Elias lo aveva ereditato da suo nonno».
- „rimediare a piccoli incidenti prima che accadessero“ – Logisch schiefe Wortwahl: Man kann nichts «beheben», bevor es geschieht; gemeint «prevenire / evitare piccoli incidenti».
- „il rumore della pioggia riprendere a cadere“ – Schiefe Verbindung: Das Geräusch «fällt» nicht; besser «sentì la pioggia riprendere a cadere».

## lmstudio-community/gemma-4-31B-it-MLX-5bit – Note 1,5

[lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) · [Texte](geschichten/it/gemma-4-31b-it-mlx@5bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „siCincinino“ – Entstelltes, nicht existierendes Wort; gemeint etwa «che le cose si compiano / maturino».

**Weiche Fehler (Auswahl)**

- „angolo giusto“ – Calque von «at the right angle»; idiomatisch «se osservati dall'angolazione giusta».
- „una chiave d'oro minuscola“ – Wortwiederholung im selben Satz nach «un minuscolo scomparto».
- „combattevano spazio“ – Unidiomatische Konstruktion; korrekt «si contendevano lo spazio con le prime automobili».
- „passato nel passato“ – Störende Wortwiederholung; besser «ogni minuto trascorso nel passato».

## lmstudio-community/gemma-4-31B-it-MLX-6bit – Note 1,5

[lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) · [Texte](geschichten/it/gemma-4-31b-it-mlx@6bit.md)

Je Geschichte im Schnitt 1,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „dodici e un quarto di un pomeriggio“ – Fehlender Artikel bei der Uhrzeit; korrekt «le dodici e un quarto di un pomeriggio di luglio».
- „per quello che sembrarono ore“ – Kongruenzfehler; korrekt «per quelle che sembrarono ore».
- „un’impulso irrazionale“ – Falscher Apostroph vor maskulinem Substantiv; korrekt «un impulso irrazionale».

**Weiche Fehler (Auswahl)**

- „angolo giusto“ – Calque von «at the right angle»; idiomatisch «se osservati dall'angolazione giusta».
- „un minuscolo slot quadrato“ – Unpassender Anglizismus und schiefer Vergleich («simile a quello di una vecchia pellicola»); idiomatisch «un minuscolo vano / alloggiamento quadrato».
- „congelata in un sorriso mentre guardava“ – Störende Wiederholung «mentre … mentre» im selben Satz; besser «congelata in un sorriso rivolto al suo amato».

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 1,7

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 1,0 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „Elias non era un uomo avo“ – «avo» (Ahn) ist kein Adjektiv und ergibt hier keinen Sinn; gemeint offenbar «ricco».
- „un capolavoro di argentistica“ – «argentistica» existiert nicht; korrekt «di argenteria» / «d'arte argentiera».

**Weiche Fehler (Auswahl)**

- „rimasta sospesa“ – Störende Wiederholung direkt nach «era semplicemente... sospeso» im Vorsatz (sospeso/sospesa unmittelbar benachbart).
- „che, si diceva, avesse riparato“ – Nach eingeschobenem «si diceva» steht im Relativsatz der Indikativ: «che, si diceva, aveva riparato» (oder «che si diceva avesse riparato» ohne Kommas).
- „potrebbe essere stato“ – Calque von «might have been» und Tempusbruch; korrekt «il tempo che avrebbe potuto essere».
- „utente veniva trasportato“ – Unpassende Wortwahl: «utente» (Nutzer, technisch) für den Besitzer einer Uhr; besser «chi lo possedeva».
- „da lasciargli il fiato sospeso“ – Schiefe Redewendung: «col fiato sospeso» bezeichnet Spannung; gemeint «da lasciarlo senza fiato» / «da togliergli il fiato».
- „fino a rendere i rami degli alberi fuori dalla finestra dei frenetici movimenti di danza“ – Schiefe Konstruktion («rendere i rami … dei movimenti»); besser «fino a trasformare il movimento dei rami … in una danza frenetica».

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 1,7

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/it/Phi-4-reasoning-plus-MLX-4bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 1,5 / 2,0 / 1,5

**Harte Fehler (Auswahl)**

- „un’intaglio raffinato“ – Falscher Apostroph vor maskulinem Substantiv; korrekt «un intaglio raffinato».
- „Ricerca portò alla scoperta“ – Fehlender Artikel am Satzanfang; korrekt «La ricerca portò alla scoperta» (bzw. «La sua ricerca»).

**Weiche Fehler (Auswahl)**

- „lo scorse subito come“ – Falsche Wortwahl: «scorgere» (erblicken) passt nicht zu «come un'opera d'arte»; gemeint «lo riconobbe subito come un'opera d'arte».
- „mentre rivedeva gli scaffali polverosi“ – Falsche Wortwahl: «rivedere» (wiedersehen/überarbeiten) statt «passava in rassegna / riordinava / frugava tra gli scaffali».
- „la sua mano inciampò su una piccola manopola“ – Schiefe Kollokation: Eine Hand «stolpert» nicht; idiomatisch «la sua mano urtò / sfiorò» bzw. «si imbatté in»; zudem Wiederholung «piccolo … piccola» im selben Satz.
- „decise di investigare ulteriormente“ – Calque von «investigate further» mit schiefem Bezug (Relativsatz «un bordo che … decise di investigare»); idiomatisch «che decise di esaminare più a fondo».
- „indirizzo era rivolto a chiunque“ – Falsche Wortwahl: Eine Adresse ist nicht «gerichtet»; gemeint «La lettera era indirizzata a chiunque …».
- „Intrappolato tra curiosità e rispetto“ – Schiefe Kollokation (Calque von «caught/torn between»); idiomatisch «Combattuto tra curiosità e rispetto».

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 1,8

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/it/gemma-4-26b-a4b-it-mxfp4.md)

Je Geschichte im Schnitt 1,0 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 2,5 / 2,0 / 1,0

**Harte Fehler (Auswahl)**

- „un lince“ – Genusfehler: «lince» ist feminin; korrekt «una lince».
- „Vi c'era scritto“ – Doppeltes Ortspronomen (vi + ci); korrekt «C'era scritto» oder «Vi era scritto».
- „inconnito“ – Nicht existierendes Wort (Französismus «inconnu»); korrekt «lo sconosciuto».

**Weiche Fehler (Auswahl)**

- „anidride“ – Sinnfehler/falsche Wortwahl: «anidride» (Anhydrid) ist kein Reinigungsmittel für Uhrwerke; gemeint etwa «benzina rettificata» / «alcol».
- „ago dei secondi“ – Falsche Wortwahl: Uhrzeiger heißt «lancetta», nicht «ago»; korrekt «la lancetta dei secondi».
- „aprì il quadrante“ – Sinnfehler: Ein Zifferblatt öffnet man nicht; gemeint «aprì la cassa / il coperchio».
- „nei momenti che l'hanno definita“ – Tempusbruch in der Vergangenheitserzählung; korrekt «che l'avevano definita» (zudem Calque von «defined»).
- „aveva mai lasciato sognare“ – Sinn unklar/schief: Ein Gegenstand, der ihn «nie träumen ließ»; gemeint wohl «che non l'aveva mai lasciato dormire / in pace».

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 1,8

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/it/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „un pezzo di argentezza pura“ – «argentezza» existiert nicht; korrekt: «un pezzo d'argento puro».
- „da un zio mai conosciuto“ – Falscher Artikel vor z-: «da uno zio».
- „un guscio vuoto di argenteo opaco“ – Adjektiv «argenteo» fälschlich als Substantiv gebraucht; korrekt: «di argento opaco».

**Weiche Fehler (Auswahl)**

- „scosse la testa, cercando di scuotere via“ – Wortwiederholung «scosse … scuotere» und Calque von «shake off»; idiomatisch «cercando di scacciare l'allucinazione».
- „Vide una luce dorata del pomeriggio“ – Schiefe Artikelsetzung; idiomatisch «Vide la luce dorata di un pomeriggio di cinquant'anni prima».
- „mentre la luna cresceva alta nel cielo terso“ – Schiefe Kollokation: Der Mond «wächst» nicht hoch am Himmel; gemeint «saliva alta» / «splendeva alta».
- „acceso solo da una singola candela“ – Falsche Wortwahl: «acceso» (angezündet) statt «illuminato/illuminata»; Bezug auf Elias bzw. die scrivania schief.
- „Fu allora che lo vide: nel riflesso del vetro“ – «lo» ohne Bezugswort und störende Wiederholung «lo vide … non vide … Vide … lo vide … vide» in direkter Folge.
- „Proprio mentre il battito dell'orologio raggiunse il culmine“ – «mentre» mit passato remoto für punktuelles Ereignis schief; besser «Proprio quando … raggiunse» oder «mentre … raggiungeva».

*Texte wortgleich mit gemma-4-26B-A4B-it-qat-4bit (gleiche Gewichte); Bewertung übernommen.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 1,8

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-4bit.md)

Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „un pezzo di argentezza pura“ – «argentezza» existiert nicht; korrekt: «un pezzo d'argento puro».
- „da un zio mai conosciuto“ – Falscher Artikel vor z-: «da uno zio».
- „un guscio vuoto di argenteo opaco“ – Adjektiv «argenteo» fälschlich als Substantiv gebraucht; korrekt: «di argento opaco».

**Weiche Fehler (Auswahl)**

- „scosse la testa, cercando di scuotere via“ – Wortwiederholung «scosse … scuotere» und Calque von «shake off»; idiomatisch «cercando di scacciare l'allucinazione».
- „Vide una luce dorata del pomeriggio“ – Schiefe Artikelsetzung; idiomatisch «Vide la luce dorata di un pomeriggio di cinquant'anni prima».
- „mentre la luna cresceva alta nel cielo terso“ – Schiefe Kollokation: Der Mond «wächst» nicht hoch am Himmel; gemeint «saliva alta» / «splendeva alta».
- „acceso solo da una singola candela“ – Falsche Wortwahl: «acceso» (angezündet) statt «illuminato/illuminata»; Bezug auf Elias bzw. die scrivania schief.
- „Fu allora che lo vide: nel riflesso del vetro“ – «lo» ohne Bezugswort und störende Wiederholung «lo vide … non vide … Vide … lo vide … vide» in direkter Folge.
- „Proprio mentre il battito dell'orologio raggiunse il culmine“ – «mentre» mit passato remoto für punktuelles Ereignis schief; besser «Proprio quando … raggiunse» oder «mentre … raggiungeva».

## lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M) – Note 1,8

[lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) · [Texte](geschichten/it/lmstudio-community--gemma-4-26b-a4b-it.md)

Je Geschichte im Schnitt 1,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 2,0 / 1,5

**Harte Fehler (Auswahl)**

- „legno massiccia“ – Kongruenzfehler; korrekt «legno massiccio».
- „Il segata“ – Falsches Wort im Titel; korrekt «Il segreto».
- „sembraramente“ – Nicht existierendes Wort; korrekt «sembrarono dissolversi» bzw. «apparentemente si dissolsero».
- „ritmode“ – Nicht existierendes Wort; korrekt «ritmico» («quel battito ritmico»).

**Weiche Fehler (Auswahl)**

- „Elia gelò“ – Calque von «froze»; idiomatisch «Elia raggelò / si irrigidì».
- „inattaccabile striatura“ – Falsche Wortwahl: «inattaccabile» (unangreifbar) passt nicht zu einer Haarsträhne; gemeint etwa «indelebile».
- „iniziò a sbiadire“ – Wortwiederholung im selben Satz nach «Le lancette iniziarono a scivolare».
- „come un piccolo cuore d'argento“ – Störende Wiederholung von «d'argento» im selben Satz (direkt nach «l'orologio da taschino d'argento»).

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 2,0

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/it/gemma-4-26b-a4b-it-4bit.md)

Je Geschichte im Schnitt 1,3 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 1,5 / 2,5 / 2,0

**Harte Fehler (Auswahl)**

- „si illuminamente“ – Nicht existierende Verbform; korrekt «si illuminarono».
- „opportunazione“ – Nicht existierendes Wort; korrekt «un'opportunità».
- „una strana magnetismo“ – Genusfehler: «magnetismo» ist maskulin; korrekt «uno strano magnetismo».
- „Eppiamo che il tempo sembrava accelerare“ – «Eppiamo» existiert nicht; korrekt «Eppure il tempo sembrava accelerare».

**Weiche Fehler (Auswahl)**

- „ultimazione del nonno“ – Falsche Wortwahl: «ultimazione» heißt Fertigstellung; gemeint «il divieto / l'ammonimento / l'ultimatum del nonno».
- „il lucchetto si sciolse“ – Schiefe Kollokation: Ein Schloss «schmilzt/löst sich» nicht; idiomatisch «il lucchetto si aprì / scattò».
- „fino a diventare una sfocatura“ – Calque von engl. «a blur of silver»; idiomatisch etwa «una macchia/scia d'argento indistinta».
- „Se era affrettato e ansioso“ – «affrettato» wird nicht auf Personen bezogen; idiomatisch «Se andava di fretta ed era ansioso» / «Se era frettoloso».
- „non chiese il prezzo“ – Sinnfehler: Der Verkäufer «fragt» nicht nach dem Preis; gemeint «non disse il prezzo» / «non chiese denaro».

## unsloth/gpt-oss-20b-GGUF (Q4_K_S) – Note 2,8

[unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) · [Texte](geschichten/it/unsloth--gpt-oss-20b.md)

Je Geschichte im Schnitt 2,3 harte und 5,3 weiche Fehler

Einzelnoten der Läufe: 3,5 / 2,5 / 2,5

**Harte Fehler (Auswahl)**

- „pergameni“ – Nicht existierende Form; korrekt «pergamene» (feminin).
- „quello che colpì più di tutti“ – Fehlendes Objektpronomen und falsche Form; korrekt «quello che la colpì più di tutto».
- „capivo un frammento di saggezza“ – Falsche Verbperson (1. statt 3. Person); korrekt «sentiva la melodia e capiva …».
- „con il tempo che continui a scorrere“ – Falscher Modus; korrekt Indikativ «che continua a scorrere».
- „In quel istante“ – Fehlende Elision vor Vokal; korrekt «In quell'istante» (kommt zweimal vor).
- „mostrii“ – Falsche Verbform; korrekt «mostrai».
- „Scrivei le prime pagine“ – Falsche Verbform; passato remoto ist «Scrissi» (dem Sinn nach wohl «Lessi»).

**Weiche Fehler (Auswahl)**

- „Il suo nuovo proprietario, però, era un uomo anziano“ – Sinnfehler: Widerspricht dem Vorsatz (Elena hat den Laden geerbt); gemeint offenbar «Il precedente proprietario».
- „si dimise“ – Falsche Wortwahl: «dimettersi» gilt für Ämter; für einen Handwerker «si ritirò».
- „una maniglia di cuoio scuro“ – Falsche Wortwahl: «maniglia» ist ein Tür-/Koffergriff; bei einer Uhr «un laccetto / una catenella».
- „un piccolo bozzolo nascosto nella base“ – Falsche Wortwahl: «bozzolo» (Kokon) ergibt hier keinen Sinn; gemeint «vano / scomparto».
- „significa che il tempo è arrivato“ – Calque von «the time has come»; idiomatisch «è giunto il momento».
- „inscrizione“ – Veraltete/unübliche Form; heute «iscrizione».

## mlx-community/Qwen4-35B-A3B-8bit – Note 3,3

[mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) · [Texte](geschichten/it/mlx-community--Qwen4-35B-A3B-8bit.md)

Je Geschichte im Schnitt 5,0 harte und 4,0 weiche Fehler

Einzelnoten der Läufe: 3,0 / 2,5 / 4,5

**Harte Fehler (Auswahl)**

- „che ci starebbe usually“ – Englisches Wort im Satz; korrekt «che ci starebbe di solito».
- „those pacchi“ – Englisches Wort im Satz; korrekt «di quei pacchi» / «dei pacchi».
- „machines da cucire“ – Englisches Wort; korrekt «macchine da cucire».
- „Lo apri.“ – Falsche Verbform (1. Person passato remoto); korrekt «Lo aprii.»
- „un incisione“ – Fehlender Apostroph vor femininem Substantiv; korrekt «un'incisione».
- „si mossero finally“ – Englisches Wort im Satz; korrekt «si mossero finalmente».
- „eueromania“ – Nicht existierendes Wort; der Einschub ist unverständlich (gemeint etwa «smaltato»).
- „se n'erano andato“ – Kongruenzfehler (Plural beim Singularsubjekt); korrekt «se n'era andato».

**Weiche Fehler (Auswahl)**

- „se ne portò via“ – Pleonastisches «ne» bei ausgedrücktem Objekt; idiomatisch «con lui si portò via l'unica cosa».
- „una delle sagome dei biscotti“ – Falsche Wortwahl: «sagome» (Umrisse/Schablonen) statt «scatole (di latta) dei biscotti».
- „grasso d'olio“ – Schiefe Kollokation; idiomatisch «sporche di grasso» bzw. «d'olio».
- „finché non sentii una resistenza gentile“ – Tempusbruch im passato-prossimo-Kontext («ho preso … l'ho avvitata»): «finché non ho sentito»; zudem «resistenza gentile» als Calque von «gentle» statt «lieve resistenza».
- „niente d'altro“ – Unidiomatisch (Gallizismus/regional); standardsprachlich «Non c'è nient'altro?»
- „Non dite a nessuno“ – Calque von «Don't tell anyone»: Objekt fehlt; idiomatisch «Non ditelo a nessuno» (kommt zweimal vor).

## DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) – Note 4,0

DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) · [Texte](geschichten/it/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md)

Je Geschichte im Schnitt 5,7 harte und 6,7 weiche Fehler

Einzelnoten der Läufe: 3,5 / 4,0 / 4,5

**Harte Fehler (Auswahl)**

- „segreti mai dette“ – Kongruenzfehler; korrekt «segreti mai detti».
- „Alzù“ – Nicht existierendes Wort am Satzanfang; der Satz ist unverständlich (gemeint evtl. «All'improvviso»).
- „ingialbite“ – Nicht existierendes Wort; korrekt «ingiallite».
- „cucciarello“ – Nicht existierendes Wort; gemeint «cucchiaino».
- „un quadrante inciso di simboli complicati“ – Falsche Präposition; korrekt «inciso con simboli» (ebenso später «inciso di parole»).
- „in modo di confondere“ – Falsche Präposition in der Wendung; korrekt «in modo da» bzw. «come per».
- „libri polverni“ – Nicht existierendes Wort; korrekt «libri polverosi».
- „per proteg“ – Satz bricht mitten im Wort ab («proteggere …»), danach setzt der Text mit einem neuen Absatz fort.

**Weiche Fehler (Auswahl)**

- „dalla zia nonna“ – Unidiomatische Verwandtschaftsbezeichnung; korrekt «dalla prozia» (kommt zweimal vor).
- „Il suo involucro era un semplice orologio da taschino“ – Sinnfehler: Die «Hülle» der Uhr ist nicht die Uhr; der Satz ist logisch verunglückt.
- „mentre accendeva la porta con il suo ticchettio meccanico“ – Sinnfehler: «eine Tür anzünden/einschalten» ergibt keinen Sinn.
- „Non era un suono di lancio“ – Sinnfehler/falsche Wortwahl: «suono di lancio» ist unverständlich (gemeint evtl. «di lancette»).
- „una stupa“ – Unpassendes Wort (buddhistisches Bauwerk, zudem maskulin: «uno stupa»); gemeint wohl «un'urna / una teca».
- „un promemoria che le vere ricchezze“ – Calque von «a reminder that»; idiomatisch «un monito a ricordare che …».

## lmstudio-community/gpt-oss-20b-GGUF (MXFP4) – Note 4,3

[lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) · [Texte](geschichten/it/lmstudio-community--gpt-oss-20b.md)

1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 5,5 harte und 4,5 weiche Fehler

Einzelnoten der Läufe: 2,5 / 4,5 / 6,0

**Harte Fehler (Auswahl)**

- „lungo i suoi dita“ – Genusfehler: Plural «dita» ist feminin; korrekt «lungo le sue dita».
- „non avrebbe mai più aperto“ – Fehlendes Reflexivpronomen/falsche Kongruenz; korrekt «la porta … non si sarebbe mai più aperta».
- „al suo nipote Luca“ – Kein Artikel bei Possessiv + Verwandtschaftsname im Singular; korrekt «a suo nipote Luca».
- „la luce del lampone“ – Falsches Wort («lampone» = Himbeere); gemeint «lampione» / «lampadario» (ebenso «sotto il lampone»).
- „la lancetta degli minuti“ – Falsche Artikelform; korrekt «dei minuti».
- „Dentro troveva“ – Nicht existierende Verbform; korrekt «Dentro trovò».
- „un vecchio pergamino“ – Nicht existierendes Wort; korrekt «una vecchia pergamena».
- „Mentre leggiava“ – Falsche Konjugation; korrekt «Mentre leggeva».

**Weiche Fehler (Auswahl)**

- „una pellicola trasparente di velluto rosso“ – Sinnfehler: Eine «durchsichtige Folie aus rotem Samt» ist widersinnig.
- „il carattere delle mani del marito“ – Falsche Wortwahl; gemeint «la grafia / la calligrafia del marito».
- „Livia sentì come se il vento cambiasse“ – Calque von «felt as if»; idiomatisch «ebbe la sensazione che il vento cambiasse».
- „custodirà più di tempo“ – Calque von «more than time»; idiomatisch «custodirà più del semplice tempo».
- „afferrò il pendolo“ – Sinnfehler: Eine Taschenuhr hat kein Pendel; gemeint «afferrò l'orologio».
- „appena al di là della manica“ – Falsche Wortwahl: «manica» (Ärmel) ergibt keinen Sinn; gemeint wohl «corona».

## Xylolabs/flung-8b-MLX-8bit – Note 6,0

[Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) · [Texte](geschichten/it/flung-8b-MLX-8bit.md)

Unbrauchbar: kein zusammenhängender Text in der Zielsprache

Einzelnoten der Läufe: 6,0 / 6,0 / 6,0

**Harte Fehler (Auswahl)**

- „N una città“ – Tippfehler/fehlender Buchstabe; korrekt «In una città».
- „spottata“ – Nicht existierendes Wort (engl. «spotted»); gemeint «situata / sperduta».
- „si viveva la taschina“ – Überzähliges «si», falsche Konstruktion; korrekt «viveva / si trovava».
- „notosciuta“ – Nicht existierendes Wort; korrekt «conosciuta / nota».
- „storiale“ – Nicht existierendes Wort; korrekt «storica».
- „magità“ – Nicht existierendes Wort; korrekt «magia» (kommt zweimal vor).
- „nei occhi“ – Falsche Artikelform vor Vokal; korrekt «negli occhi» (kommt zweimal vor).
- „famuta“ – Nicht existierendes Wort; korrekt «famosa».

**Weiche Fehler (Auswahl)**

- „Orologio della Taschina d'Argento“ – Sinnfehler: «orologio da taschino» ist zu einem Ort/Wesen namens «taschina» umgedeutet; ergibt keinen Sinn.
- „che non aveva mai ricordato“ – Sinn unverständlich (gemeint evtl. «che nessuno aveva mai svelato»).
- „il mondo di vita“ – Schief; gemeint «il modo di vivere».
- „Durante il orologio“ – Sinnfehler: «während der Uhr» ist bedeutungslos.
- „il coraggio successivo“ – Sinnlose Kollokation.
- „Da quel punto fine“ – Unidiomatisch; korrekt «Da quel momento in poi».

## mlx-community/gemma-4-31b-8bit – Note –

[mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) · [Texte](geschichten/it/gemma-4-31b.md)

Nicht benotet: Basismodell ohne „-it“, nur 1 von 3 Läufen ergab eine Geschichte

**Harte Fehler (Auswahl)**

- Lauf 1 gibt nur Leerzeilen aus, bis das Token-Limit erreicht ist
- Lauf 2 liefert gar keinen Text
- Lauf 3 wiederholt zuerst den Auftrag und schreibt dann eine Geschichte (614 Wörter); sie wurde nicht geprüft

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*


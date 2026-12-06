# Italienisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,7 weiche Fehler | 55,1 | [Texte](geschichten/it/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 2 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,3 | Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler | 24,3 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 3 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 2,0 weiche Fehler | 8,6 | [Texte](geschichten/it/gemma-4-31B-it-MLX-8bit.md) |
| 4 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler | 82,6 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 5 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 8,0 | [Texte](geschichten/it/Phi-4-reasoning-plus-MLX-4bit.md) |
| 6 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 1,7 weiche Fehler | 76,8 | [Texte](geschichten/it/gemma-4-26b-a4b-it-mxfp4.md) |
| 7 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler | 77,8 | [Texte](geschichten/it/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 8 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,8 | Je Geschichte im Schnitt 1,0 harte und 2,3 weiche Fehler | 77,8 | [Texte](geschichten/it/gemma-4-26B-A4B-it-qat-4bit.md) |
| 9 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 2,0 | Je Geschichte im Schnitt 1,3 harte und 1,7 weiche Fehler | 80,6 | [Texte](geschichten/it/gemma-4-26b-a4b-it-4bit.md) |
| 10 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | – |  | 60,5 | [Texte](geschichten/it/unsloth--gpt-oss-20b.md) |
| 11 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | – |  | 50,7 | [Texte](geschichten/it/lmstudio-community--gpt-oss-20b.md) |
| 12 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | – |  | 27,0 | [Texte](geschichten/it/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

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


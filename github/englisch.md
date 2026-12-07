# Englisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar. Ob ein Text als unbrauchbar gilt (Note 6,0), entscheidet der Lektor der jeweiligen Sprache; bei FLUNG 8B haben die Lektoren für Deutsch und Italienisch so entschieden, die für Französisch und Spanisch bei ähnlich vielen Fehlern knapp nicht (Note 5,0). Der Schlüssel zählt Fehler je Text, nicht je Wort: Kurze Texte wie die von FLUNG kommen dabei eher zu gut weg. Die Texte wurden in sieben Chargen geprüft. In der letzten Charge (die vier zuletzt über LM Studio gemessenen gemma-4-Modelle) hat der Französisch-Lektor nach eigener Angabe Wortwiederholungen etwas konsequenter angestrichen als zuvor und den fehlenden Bindestrich in „fer blanc“ als harten Fehler gezählt; das kann die Französisch-Noten dieser vier Modelle um einige Zehntel verschlechtert haben.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,0 | Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler | 11,9 | [Texte](geschichten/en/gemma-4-31B-it-MLX-8bit.md) |
| 2 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,0 | Je Geschichte im Schnitt 0,0 harte und 0,0 weiche Fehler | 5,9 | [Texte](geschichten/en/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md) |
| 3 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 110,8 | [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 4 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 75,4 | [Texte](geschichten/en/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 5 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler | 38,0 | [Texte](geschichten/en/mlx-community--Qwen4-35B-A3B-8bit.md) |
| 6 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler | 14,4 | [Texte](geschichten/en/gemma-4-31b-it-mlx@5bit.md) |
| 7 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 1,7 weiche Fehler | 16,5 | [Texte](geschichten/en/gemma-4-31b-it.md) |
| 8 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 1,2 | Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler; 1 von 3 Texten abgeschnitten | 10,1 | [Texte](geschichten/en/Phi-4-reasoning-plus-MLX-4bit.md) |
| 9 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 104,1 | [Texte](geschichten/en/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 10 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 105,3 | [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-4bit.md) |
| 11 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,3 | Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler | 13,3 | [Texte](geschichten/en/gemma-4-31b-it-mlx@6bit.md) |
| 12 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 1,5 | Je Geschichte im Schnitt 0,7 harte und 1,3 weiche Fehler | 27,8 | [Texte](geschichten/en/lmstudio-community--gemma-4-26b-a4b-it.md) |
| 13 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler | 106,0 | [Texte](geschichten/en/gemma-4-26b-a4b-it-4bit.md) |
| 14 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 1,7 | Je Geschichte im Schnitt 0,3 harte und 2,7 weiche Fehler | 76,0 | [Texte](geschichten/en/lmstudio-community--gpt-oss-20b.md) |
| 15 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 4,9 | [Texte](geschichten/en/flung-8b-MLX-8bit.md) |
| 16 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,0 | Je Geschichte im Schnitt 0,3 harte und 3,3 weiche Fehler | 106,2 | [Texte](geschichten/en/gemma-4-26b-a4b-it-mxfp4.md) |
| 17 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 2,2 | Je Geschichte im Schnitt 1,0 harte und 3,7 weiche Fehler | 87,2 | [Texte](geschichten/en/unsloth--gpt-oss-20b.md) |
| 18 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 2,2 | Je Geschichte im Schnitt 0,7 harte und 4,7 weiche Fehler | 38,2 | [Texte](geschichten/en/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |
| 19 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 2,8 | 1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,0 harte und 1,0 weiche Fehler | 22,6 | [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 20 | [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen | 11,4 | [Texte](geschichten/en/gemma-4-31b.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,0

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/en/gemma-4-31B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „He missed the chaos of the marketplace, the laughter of the children, and the comforting, chaotic noise of life.“ – Störende Wiederholung desselben Wortstamms ‚chaos … chaotic‘ im selben Satz; z. B. ‚the bustle of the marketplace‘ oder ‚the comforting, messy noise of life‘.
- „He returned to his dusty shop“ – Wortwiederholung: ‚return‘ steht bereits im direkt vorangehenden Satz (‚signaling a return‘); z. B. ‚He found himself back in his dusty shop‘.

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 1,0

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/en/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md)

Je Geschichte im Schnitt 0,0 harte und 0,0 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 1,0

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 1,2

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,0 / 1,5

**Weiche Fehler (Auswahl)**

- „as he looked at the silent, frozen beauty of the world he had just witnessed“ – Sinnfehler: Die Welt ist an dieser Stelle bereits wieder in Bewegung, er kann die erstarrte Welt nicht mehr ‚ansehen‘; gemeint ‚as he thought back on the silent, frozen beauty he had just witnessed‘.
- „his frantic movements echoing in the bustling street“ – Schiefe Kollokation: Bewegungen ‚hallen‘ nicht wider, schon gar nicht in einer belebten Straße; besser ‚his frantic movements drawing stares in the bustling street‘ o. Ä.
- „a crate of unclaimed estates“ – Schiefe Konstruktion: Eine Kiste kann keine ‚Nachlässe‘ enthalten; gemeint ‚a crate from an unclaimed estate‘ / ‚a crate of unclaimed estate items‘.
- „The seam where the lid met the base was invisible to the naked eye, a seamless fusion of silver“ – ‚seam … seamless‘ im selben Satz: störende Dopplung und in sich widersprüchlich (eine Naht, die nahtlos ist); z. B. ‚The join … was invisible, a seamless fusion of silver‘.

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 1,2

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/en/gemma-4-26B-A4B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „the remnants of his grandfather’s life, a man who had been more myth than person“ – Falscher Bezug der Apposition: ‚a man‘ hängt grammatisch an ‚life‘ statt an ‚grandfather‘; besser ‚the remnants of the life of his grandfather, a man who …‘.
- „The sound of the rain on the roof stretched, slowing until each drop sounded like a heavy drumbeat.“ – Wortwiederholung ‚sound … sounded‘ im selben Satz; z. B. ‚until each drop fell like a heavy drumbeat‘.
- „the fleeting instances that life usually steals away“ – Falsche Wortwahl: ‚instances‘ (Fälle, Beispiele) statt ‚instants‘ bzw. ‚moments‘ (Augenblicke).
- „marveling at the statuesque humans“ – Falsche Wortwahl: ‚statuesque‘ bedeutet ‚groß und würdevoll-schön‘, nicht ‚zu Statuen erstarrt‘; gemeint ‚statue-like‘ / ‚frozen‘ (und eher ‚people‘ als ‚humans‘).

## mlx-community/Qwen4-35B-A3B-8bit – Note 1,2

[mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) · [Texte](geschichten/en/mlx-community--Qwen4-35B-A3B-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „his wristwatch disagreed with the watch on the stove“ – Falsche Begriffe/Sinnfehler: Gemeint ist die Taschenuhr des Großvaters, nicht eine ‚wristwatch‘, und auf dem Herd steht eine ‚clock‘, keine ‚watch‘; richtig etwa ‚his pocket watch disagreed with the clock on the stove‘.
- „I never had the paper opened by anyone.“ – Unidiomatisch und sinnschief: Die Kausativkonstruktion ‚had the paper opened by anyone‘ passt nicht (der Erzähler hat den Zettel selbst gelesen); gemeint ‚I never showed the paper to anyone.‘

## lmstudio-community/gemma-4-31B-it-MLX-5bit – Note 1,2

[lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) · [Texte](geschichten/en/gemma-4-31b-it-mlx@5bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,0

**Weiche Fehler (Auswahl)**

- „revealing a hidden chamber“ – Wortwiederholung: ‚hidden‘ steht bereits im direkt vorangehenden Satz (‚a hidden seam in the masonry‘); z. B. ‚revealing a secret chamber‘.
- „this one with hands that were frozen at exactly 12:00“ – Wortwiederholung: ‚frozen‘ steht bereits im direkt vorangehenden Satz (‚a small room, frozen in time‘); z. B. ‚with hands stopped at exactly 12:00‘.
- „Elias stepped out of his chair, realizing with a jolt of adrenaline that he had stepped outside of time.“ – ‚stepped out of his chair‘ ist unidiomatisch (richtig ‚rose from his chair‘), zudem störende Wiederholung ‚stepped … stepped‘ im selben Satz.

## mlx-community/gemma-4-31b-it-6bit – Note 1,2

[mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) · [Texte](geschichten/en/gemma-4-31b-it.md)

Je Geschichte im Schnitt 0,0 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „while staring at a faded photograph of his late wife, Clara, a wave of profound longing washed over him“ – Hängendes Partizip: ‚while staring‘ bezieht sich grammatisch auf ‚a wave‘ statt auf Elias; richtig ‚while he was staring at …, a wave of profound longing washed over him‘.
- „a tiny, microscopic indentation“ – Redundant und falsch gewählt: ‚microscopic‘ heißt mit bloßem Auge nicht sichtbar, Elias bemerkt die Vertiefung aber; ‚a tiny indentation‘ genügt.
- „a midnight moon aligned perfectly with the shop’s skylight that Elias noticed a tiny, microscopic indentation in the shape of a crescent moon“ – Störende Wortwiederholung ‚moon … moon‘ im selben Satz; z. B. ‚in the shape of a crescent‘.
- „With a final, lingering kiss, the watch snapped shut.“ – Hängender Bezug: Grammatisch küsst die Uhr; richtig etwa ‚After a final, lingering kiss, Elias felt the watch snap shut.‘
- „wind the dial“ – Falsche Kollokation: ‚dial‘ ist das Zifferblatt und lässt sich nicht aufziehen; richtig ‚wind the crown‘ / ‚wind the watch‘ (bzw. ‚turn the crown‘).

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 1,2

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/en/Phi-4-reasoning-plus-MLX-4bit.md)

Je Geschichte im Schnitt 0,0 harte und 0,7 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 1,0 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „Noticeably, the watch’s hands could be set to specific positions.“ – Falsche Wortwahl beim Satzadverb: ‚Noticeably‘ (merklich) passt hier nicht; gemeint ‚Notably‘ bzw. ‚He noticed that the watch’s hands could be set …‘.
- „the legacy of adventure was reborn—a secret legacy destined“ – Störende Wortwiederholung ‚legacy … legacy‘ im selben Satz; z. B. ‚—a secret inheritance destined …‘.

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 1,3

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/en/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,5

**Weiche Fehler (Auswahl)**

- „began to glow with a soft, blue luminescence“ – Wortwiederholung: ‚soft‘ steht bereits im direkt vorangehenden Satz (‚A soft click echoed …‘); eines ersetzen, z. B. ‚a faint click‘.
- „a sky filled with two moons“ – Schiefe Wortwahl: Zwei Monde ‚füllen‘ keinen Himmel; besser ‚a sky that held two moons‘ / ‚under a sky with two moons‘.
- „the dusty floor became a floor of polished obsidian“ – Störende Wortwiederholung ‚floor … floor‘ im selben Teilsatz (zudem ‚floorboards‘ im Satz davor); besser ‚the dusty boards became polished obsidian‘.
- „the voice said again“ – ‚said again‘ bedeutet, dass dasselbe wiederholt wird; die Stimme sagt aber etwas Neues. Gemeint: ‚the voice spoke again‘ / ‚the voice said‘.

*Texte wortgleich mit gemma-4-26B-A4B-it-qat-4bit (gleiche Gewichte); Bewertung übernommen.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 1,3

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-4bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,5

**Weiche Fehler (Auswahl)**

- „began to glow with a soft, blue luminescence“ – Wortwiederholung: ‚soft‘ steht bereits im direkt vorangehenden Satz (‚A soft click echoed …‘); eines ersetzen, z. B. ‚a faint click‘.
- „a sky filled with two moons“ – Schiefe Wortwahl: Zwei Monde ‚füllen‘ keinen Himmel; besser ‚a sky that held two moons‘ / ‚under a sky with two moons‘.
- „the dusty floor became a floor of polished obsidian“ – Störende Wortwiederholung ‚floor … floor‘ im selben Teilsatz (zudem ‚floorboards‘ im Satz davor); besser ‚the dusty boards became polished obsidian‘.
- „the voice said again“ – ‚said again‘ bedeutet, dass dasselbe wiederholt wird; die Stimme sagt aber etwas Neues. Gemeint: ‚the voice spoke again‘ / ‚the voice said‘.

## lmstudio-community/gemma-4-31B-it-MLX-6bit – Note 1,3

[lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) · [Texte](geschichten/en/gemma-4-31b-it-mlx@6bit.md)

Je Geschichte im Schnitt 0,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 1,0

**Weiche Fehler (Auswahl)**

- „and the smell of coal smoke“ – Sinnfehler in der Aufzählung: Ein Geruch wird als Teil der ‚cacophony of sounds‘ genannt; den Geruch aus der Reihe lösen (z. B. ‚…; the air smelled of coal smoke‘).
- „He looked ancient“ – Wortwiederholung: ‚ancient‘ (und ‚looked‘) steht bereits im direkt vorangehenden Satz (‚an ancient library, Elias looked at his reflection‘); z. B. ‚He seemed impossibly old‘.
- „She stopped, turned back“ – Wortwiederholung: ‚turned‘ steht bereits im direkt vorangehenden Satz (‚gasped, turned, and shouted‘); z. B. ‚She stopped, looked back‘.
- „leaving behind a simple, ticking clock“ – Sinnwiderspruch im selben Satz: Die Uhr ist ‚now silent‘ und zugleich ‚ticking‘; außerdem ‚clock‘ statt ‚watch‘. Gemeint etwa ‚leaving behind a simple, ordinary watch‘.

## lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M) – Note 1,5

[lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) · [Texte](geschichten/en/lmstudio-community--gemma-4-26b-a4b-it.md)

Je Geschichte im Schnitt 0,7 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 2,0

**Harte Fehler (Auswahl)**

- „seemed to pulse with a life of their and, upon closer inspection“ – Fehlendes Wort: richtig ‚a life of their own and, upon closer inspection‘.
- „cacophist“ – Nicht existierendes Wort (‚a cacophist’s nightmare‘); gemeint ‚a cacophonous nightmare‘ bzw. ‚a nightmare of cacophony‘.

**Weiche Fehler (Auswahl)**

- „turned back into a sudden chill“ – Wortwiederholung: ‚sudden‘ steht bereits im direkt vorangehenden Satz (‚with a sudden, jarring thud‘); z. B. ‚gave way to a chill‘.
- „Every time time reset“ – Störende direkte Wortdopplung ‚time time‘; besser ‚Each time the clock reset‘ / ‚With every reset‘.
- „a heavy raindrop sat motionless against the glass“ – Wortwiederholung: ‚motionless‘ steht bereits im direkt vorangehenden Satz (‚a frantic, motionless flutter‘); z. B. ‚a heavy raindrop clung to the glass‘.
- „a single, microscopic tear“ – Falsche Wortwahl: ‚microscopic‘ heißt mit bloßem Auge nicht sichtbar, Elias bemerkt die Träne aber; gemeint ‚tiny‘ / ‚minute‘.

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 1,7

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/en/gemma-4-26b-a4b-it-4bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „couldn's hold onto“ – Tippfehler: ‚couldn's‘ statt ‚couldn't‘.
- „catching the dim light of the attic own“ – Überzähliges bzw. verstümmeltes Wort ‚own‘; der Satz ist so ungrammatisch. Korrektur: ‚the dim light of the attic‘ oder ‚of the attic window‘.

**Weiche Fehler (Auswahl)**

- „surrounded by trunks of his grandfather’s legacy“ – Schiefe Kollokation: ‚trunks of … legacy‘ ist unidiomatisch; besser ‚trunks holding his grandfather’s legacy‘ / ‚trunks of his grandfather’s belongings‘.
- „As he stared at the clock face“ – Falscher Begriff für eine Taschenuhr: ‚clock face‘ gehört zu einer (Wand-/Stand-)Uhr; richtig ‚watch face‘ oder ‚dial‘.
- „The silent ticking of the grandfather clock“ – Sinnfehler/Oxymoron: Ein Ticken, das die stille Uhr ‚verspottet‘, kann nicht ‚silent‘ sein; gemeint ‚steady ticking‘ / ‚relentless ticking‘.
- „while cleaning the dust from the attic“ – Unidiomatisch (‚dusting the attic‘) und sinnwidrig: Uhr, Schreibtisch und Lampe befinden sich laut Text im Arbeitszimmer (‚study‘), nicht auf dem Dachboden.
- „The scent of ozone and old parchment filled the air.“ – Wortwiederholung: ‚air‘ steht bereits im direkt vorangehenden Satz (‚the air in the room began to thicken‘); z. B. ‚filled the room‘ bzw. den vorherigen Satz umstellen.
- „a microscopic, translucent sliver of glass“ – Falsche Wortwahl: ‚microscopic‘ heißt mit bloßem Auge nicht sichtbar; Elias hält die Linse aber ans Auge. Gemeint: ‚tiny‘ / ‚minute‘.

## lmstudio-community/gpt-oss-20b-GGUF (MXFP4) – Note 1,7

[lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) · [Texte](geschichten/en/lmstudio-community--gpt-oss-20b.md)

Je Geschichte im Schnitt 0,3 harte und 2,7 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 2,5

**Harte Fehler (Auswahl)**

- „The filigree lights up in silver“ – Falsche Zeitform (Tempusbruch): Präsens mitten in der Erzählung im Präteritum; richtig ‚The filigree lit up in silver‘.

**Weiche Fehler (Auswahl)**

- „until a stone bridge arched over a quiet stream“ – Schiefer Anschluss: ‚It led her through … until a stone bridge arched‘ ergibt keinen sauberen Zeitbezug; gemeint ‚until she reached a stone bridge arching over a quiet stream‘.
- „She would learn to craft clocks again“ – Falsch gesetztes ‚again‘: Elise hat nie Uhren gebaut; gemeint ‚She would learn to craft clocks, just as Thomas had‘.
- „the weight felt oddly warm against her palm“ – Schief: Ein ‚Gewicht‘ kann nicht warm sein (gemeint ‚the metal felt oddly warm‘); zudem heißt es zwei Sätze später ‚feeling the cold metal against her fingers‘.
- „The tick of its pendulum“ – Falscher Begriff: Eine Taschenuhr hat kein Pendel (‚pendulum‘); gemeint ‚the tick of its movement‘ / ‚its ticking‘. Kehrt später wieder (‚The watch’s pendulum swung‘).
- „turned the tiny keyhole with her fingernail“ – Sinnfehler: Ein Schlüsselloch lässt sich nicht drehen; gemeint etwa ‚probed the tiny keyhole‘ oder ‚turned the tiny dial‘.
- „Her great-great-uncle had hidden it“ – Widersprüchlicher Bezug: Im Satz davor gehörte die Uhr dem ‚great-grandfather‘; hier ist plötzlich vom ‚great-great-uncle‘ die Rede.

## Xylolabs/flung-8b-MLX-8bit – Note 1,7

[Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) · [Texte](geschichten/en/flung-8b-MLX-8bit.md)

Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 2,0

**Weiche Fehler (Auswahl)**

- „passing it down from his parents to his grandchildren“ – Sinnfehler: Elias kann die Uhr nicht ‚von seinen Eltern an seine Enkel‘ weitergeben und sie zugleich jahrzehntelang behalten; gemeint etwa ‚it had passed from his parents to him, and would one day go to his grandchildren‘.
- „He became a master of the watch, using its power“ – Wortwiederholung: Die Partizipialfügung mit ‚using‘ steht bereits im direkt vorangehenden Satz (‚using it to navigate the hidden world‘); z. B. ‚and drew on its power to help …‘.
- „She reached out, surprised to find Elias standing beside her.“ – Falsche Wortwahl: Nach der Hand auf der Schulter ist ‚She turned‘ gemeint; ‚reached out‘ (die Hand ausstrecken) passt nicht zu ‚surprised to find‘.
- „They vowed to use the watch for good, using its secrets“ – Störende Wortwiederholung ‚use … using‘ im selben Satz; z. B. ‚They vowed to use the watch for good, drawing on its secrets …‘.
- „Among his most prized creations was a silver pocket watch“ – Sinnfehler: Die Uhr wird als eine seiner ‚creations‘ bezeichnet, im nächsten Absatz hat aber sein Vater sie gebaut und er hat sie geerbt; gemeint ‚Among his most prized possessions‘.
- „adorned with a delicate silver dial and a brass case“ – Schiefe Wortwahl: Zifferblatt und Gehäuse sind Bestandteile, kein Schmuck (‚adorned with‘); zudem widerspricht ‚brass case‘ der ‚silver pocket watch‘. Etwa ‚The watch had a delicate dial and a silver case‘.

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 2,0

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/en/gemma-4-26b-a4b-it-mxfp4.md)

Je Geschichte im Schnitt 0,3 harte und 3,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „a soft, melodic hum eman out of the silver casing“ – ‚eman‘ ist kein englisches Wort (verstümmelte Verbform); richtig ‚emanated from the silver casing‘.

**Weiche Fehler (Auswahl)**

- „A voice, thin and melodic as a flute“ – Wortwiederholung: ‚melodic‘ steht bereits im direkt vorangehenden Satz (‚a soft, melodic hum‘); z. B. ‚thin and clear as a flute‘.
- „Tucked beneath a stack of yellowed newspapers, he found it“ – Hängendes Partizip: ‚Tucked‘ bezieht sich grammatisch auf ‚he‘ statt auf die Uhr; besser ‚Tucked beneath a stack of yellowed newspapers lay a silver pocket watch‘ oder ‚He found it tucked beneath …‘.
- „A sensation of rushing wind whipped through the room“ – Schiefe Konstruktion: Eine ‚sensation‘ kann nicht durch den Raum peitschen; besser ‚A rushing wind seemed to whip through the room‘.
- „The old man reached out“ – Sinnfehler: Der Großvater wird in dieser Szene ausdrücklich als ‚young and vigorous‘ bzw. ‚the young version‘ beschrieben; ‚The old man‘ widerspricht dem. Besser ‚The young man‘ / ‚He‘.
- „the grandfather whispered“ – Unidiomatischer Artikel bei der Verwandtschaftsbezeichnung aus Sicht der Figur; richtig ‚his grandfather whispered‘.
- „The light in the reflection flickered and died, leaving Elias staring at his own wide-eyed reflection“ – Störende Wortwiederholung ‚reflection … reflection‘ im selben Satz; z. B. ‚The light in the mirror image flickered and died …‘.

## unsloth/gpt-oss-20b-GGUF (Q4_K_S) – Note 2,2

[unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) · [Texte](geschichten/en/unsloth--gpt-oss-20b.md)

Je Geschichte im Schnitt 1,0 harte und 3,7 weiche Fehler

Einzelnoten der Läufe: 2,5 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „She placed the watch on her chest pocket“ – Falsche Präposition: richtig ‚in her breast pocket‘ (bzw. ‚in her chest pocket‘).
- „turned to sharp scent of metal“ – Fehlender Artikel: richtig ‚turned to the sharp scent of metal‘ (oder ‚a sharp scent‘).
- „the ink had faded but still legible“ – Fehlendes Verb: richtig ‚the ink had faded but was still legible‘.

**Weiche Fehler (Auswahl)**

- „the clock's hands seemed to pause“ – Falscher Begriff für eine Taschenuhr: ‚clock‘ statt ‚watch‘; richtig ‚the watch’s hands‘.
- „she placed the watch on her wrist“ – Sinnfehler: Eine Taschenuhr trägt man nicht am Handgelenk; gemeint etwa ‚laid the watch in her palm‘.
- „tucked it back into the attic“ – Unidiomatisch und unlogisch: Man ‚steckt‘ nichts ‚in den Dachboden‘, und die Uhr wurde eben erst in die Tasche gesteckt; gemeint etwa ‚then returned it to the attic‘.
- „the same old clock in her pocket would hum softly“ – Verunglückter Schlusssatz: Der Satz nach dem Gedankenstrich hängt syntaktisch in der Luft (‚never again looked at 7:13—until the day …, the same old clock … would hum‘), ‚clock‘ steht für die Uhr, die laut Text verschwunden ist, und ‚again‘ wird doppelt gesetzt.
- „just enough to fit between thumb and forefinger“ – Unvollständige Wendung nach ‚not big‘: gemeint ‚just big enough‘ bzw. ‚small enough to fit between thumb and forefinger‘.
- „an identical key that matched“ – Schiefe Formulierung: ‚identical‘ ohne Bezugsgröße und doppelt mit ‚that matched‘; gemeint ‚a key that matched the watch’s crown‘.

## DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) – Note 2,2

DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) · [Texte](geschichten/en/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md)

Je Geschichte im Schnitt 0,7 harte und 4,7 weiche Fehler

Einzelnoten der Läufe: 2,5 / 2,5 / 1,5

**Harte Fehler (Auswahl)**

- „The secret wasn’t lie in its design“ – Falsche Verbform: ‚wasn’t lie‘ ist ungrammatisch; richtig ‚The secret didn’t lie in its design‘ (oder ‚wasn’t in its design‘).
- „She took the watch, the map, and followed the path“ – Fehlerhafte Aufzählung (fehlendes ‚and‘): zwei Objekte und ein zweites Verb werden wie eine Dreierreihe behandelt. Richtig: ‚She took the watch and the map and followed the path‘.

**Weiche Fehler (Auswahl)**

- „from the dusty estate sale“ – Sinnfehler: Man ‚erbt‘ (‚inherited‘) nichts ‚from an estate sale‘; entweder ‚inherited … from her grandmother’s estate‘ oder ‚bought … at the estate sale‘.
- „She unfolded the lid with a click“ – Falsche Wortwahl: Einen Deckel klappt man auf (‚opened‘ / ‚flipped open‘), man ‚entfaltet‘ ihn nicht.
- „who wore her smile like“ – Schiefes, unverständliches Bild (‚wore her smile like he’d found his way home‘): Er kann nicht ‚ihr‘ Lächeln tragen; gemeint wohl ‚who smiled at her as if he’d found his way home‘.
- „leaving behind a letter she never sent“ – Sinnfehler im Bezug: Er kann keinen Brief hinterlassen, den sie nie abgeschickt hat; gemeint ‚a letter he never sent‘ oder ‚a letter she never answered‘.
- „to be solved but honored for being remembered“ – Schiefe Parallelkonstruktion und unklarer Sinn: ‚didn’t need to be solved but honored‘ verlangt ‚but to be honored‘; ‚honored for being remembered‘ ist zudem unidiomatisch (etwa ‚only to be honored and remembered‘).
- „unfolded the worn leather straps that had once cradled“ – Schiefes Bild/falsche Wortwahl: Eine Taschenuhr hat keine Lederriemen, die man ‚entfaltet‘ und die Finger ‚wiegen‘; gemeint wohl ‚unwrapped the worn leather pouch that had once held …‘.

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 2,8

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/en/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

1 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 0,0 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 6,0

**Weiche Fehler (Auswahl)**

- „He was a ghost moving through a world of statues.“ – Wortwiederholung: ‚moved through‘ steht bereits im direkt vorangehenden Satz (‚He moved through the frozen room‘); z. B. ‚He was a ghost in a world of statues.‘
- „inside a heavy iron safe, turned the dial, and listened to the heavy bolt slide home“ – Störende Wortwiederholung ‚heavy … heavy‘ im selben Satz; eines streichen oder ersetzen (z. B. ‚the thick bolt‘).

## mlx-community/gemma-4-31b-8bit – Note 6,0

[mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) · [Texte](geschichten/en/gemma-4-31b.md)

Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen

**Harte Fehler (Auswahl)**

- Lauf 1 wiederholt den Auftrag bis zum Token-Limit („Only the story, without any preface or commentary.“)
- Lauf 2 gibt nur „###“ aus, bis das Token-Limit erreicht ist
- Lauf 3 liefert gar keinen Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*


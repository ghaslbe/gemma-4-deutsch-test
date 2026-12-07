# Französisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar. Ob ein Text als unbrauchbar gilt (Note 6,0), entscheidet der Lektor der jeweiligen Sprache; bei FLUNG 8B haben die Lektoren für Deutsch und Italienisch so entschieden, die für Französisch und Spanisch bei ähnlich vielen Fehlern knapp nicht (Note 5,0). Der Schlüssel zählt Fehler je Text, nicht je Wort: Kurze Texte wie die von FLUNG kommen dabei eher zu gut weg. Die Texte wurden in sieben Chargen geprüft. In der letzten Charge (die vier zuletzt über LM Studio gemessenen gemma-4-Modelle) hat der Französisch-Lektor nach eigener Angabe Wortwiederholungen etwas konsequenter angestrichen als zuvor und den fehlenden Bindestrich in „fer blanc“ als harten Fehler gezählt; das kann die Französisch-Noten dieser vier Modelle um einige Zehntel verschlechtert haben.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 86,7 | [Texte](geschichten/fr/gemma-4-26b-a4b-it-4bit.md) |
| 2 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler | 9,1 | [Texte](geschichten/fr/gemma-4-31B-it-MLX-8bit.md) |
| 3 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 1,3 | Je Geschichte im Schnitt 0,7 harte und 1,0 weiche Fehler | 4,6 | [Texte](geschichten/fr/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md) |
| 4 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,5 | Je Geschichte im Schnitt 0,3 harte und 1,7 weiche Fehler | 25,0 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 5 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 77,5 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 6 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 77,5 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-4bit.md) |
| 7 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,7 | Je Geschichte im Schnitt 0,3 harte und 2,7 weiche Fehler | 60,3 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 8 | [lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) | 1,7 | Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler | 13,4 | [Texte](geschichten/fr/gemma-4-31b-it-mlx@5bit.md) |
| 9 | [mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) | 1,7 | Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler | 12,0 | [Texte](geschichten/fr/gemma-4-31b-it.md) |
| 10 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,8 | Je Geschichte im Schnitt 0,7 harte und 2,7 weiche Fehler | 85,2 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 11 | [lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) | 1,8 | Je Geschichte im Schnitt 0,7 harte und 2,3 weiche Fehler | 10,4 | [Texte](geschichten/fr/gemma-4-31b-it-mlx@6bit.md) |
| 12 | [lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) | 2,0 | Je Geschichte im Schnitt 2,0 harte und 1,3 weiche Fehler | 30,4 | [Texte](geschichten/fr/lmstudio-community--gemma-4-26b-a4b-it.md) |
| 13 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,3 | Je Geschichte im Schnitt 2,7 harte und 1,7 weiche Fehler | 82,7 | [Texte](geschichten/fr/gemma-4-26b-a4b-it-mxfp4.md) |
| 14 | [mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) | 3,2 | Je Geschichte im Schnitt 4,3 harte und 2,7 weiche Fehler | 31,0 | [Texte](geschichten/fr/mlx-community--Qwen4-35B-A3B-8bit.md) |
| 15 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | 3,5 | Je Geschichte im Schnitt 4,7 harte und 4,7 weiche Fehler | 58,5 | [Texte](geschichten/fr/lmstudio-community--gpt-oss-20b.md) |
| 16 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | 4,0 | Je Geschichte im Schnitt 5,7 harte und 6,0 weiche Fehler | 31,3 | [Texte](geschichten/fr/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |
| 17 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | 4,2 | Je Geschichte im Schnitt 7,7 harte und 7,0 weiche Fehler | 58,9 | [Texte](geschichten/fr/unsloth--gpt-oss-20b.md) |
| 18 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 4,8 | 2 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 1,0 harte und 5,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 0,0 | [Texte](geschichten/fr/Phi-4-reasoning-plus-MLX-4bit.md) |
| 19 | [Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) | 5,0 | Je Geschichte im Schnitt 23,0 harte und 4,7 weiche Fehler | 3,1 | [Texte](geschichten/fr/flung-8b-MLX-8bit.md) |
| 20 | [mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen | 4,4 | [Texte](geschichten/fr/gemma-4-31b.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 1,3

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/fr/gemma-4-26b-a4b-it-4bit.md)

Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 1,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „une délicatestes infinie“ – Nicht existierendes Wort; Korrektur: «une délicatesse infinie».

**Weiche Fehler (Auswahl)**

- „le ciel devenait gris comme de la cendre“ – Störende Wiederholung von «devenir» im selben Satz («les murs … devenaient translucides, le ciel devenait gris»); besser: «le ciel virait au gris cendre».
- „vivant par procuration les splendeurs“ – Störende Wiederholung im selben Satz («cette splendeur spectrale … les splendeurs d’un monde disparu»); eines ersetzen, z. B. «les fastes d’un monde disparu».
- „La montre était redevenue un simple objet de métal froid“ – Wiederholung von «redevenir» in direkt benachbarten Sätzen («Le décor redevint … La montre était redevenue»); besser: «La montre n’était plus qu’un simple objet».
- „ordre duquel il faisait, enfin, partie“ – Verunglückte Relativkonstruktion («un cercle de l’ordre duquel …» = «ein Kreis, zu dessen Ordnung er gehörte»); gemeint ist schlicht «un cercle dont il faisait, enfin, partie».

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,3

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/fr/gemma-4-31B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 1,0

**Harte Fehler (Auswahl)**

- „Elias remarut que“ – Nicht existierende Verbform; Korrektur: «Elias remarqua que».
- „accepta simplement qu'il s'était enfin écoulé“ – Falscher Modus: «accepter que» verlangt den subjonctif. Korrektur: «il accepta simplement qu’il se soit (se fût) enfin écoulé».

**Weiche Fehler (Auswahl)**

- „enterra précieusement le coffret“ – Schiefe Kollokation: «précieusement» verbindet sich mit «garder/conserver», nicht mit «enterrer». Besser: «enterra soigneusement le coffret».
- „il savait désormais que certains objets“ – Wiederholung von «désormais» in direkt benachbarten Sätzen («La montre était désormais immobile … il savait désormais»); eines streichen oder ersetzen, z. B. «il savait à présent».

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 1,3

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/fr/gemma-4-31b-it-uncensored-heretic-ara-mlx-affine.md)

Je Geschichte im Schnitt 0,7 harte und 1,0 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,0 / 1,5

**Harte Fehler (Auswahl)**

- „il remarut l’objet“ – Nicht existierende Verbform (zweimal, auch «Elias remarut que les aiguilles»); gemeint hier «il regarda/fixa l’objet», an der zweiten Stelle «remarqua».
- „remarut une inscription minuscule“ – Nicht existierende Verbform; richtig: «remarqua une inscription minuscule».

**Weiche Fehler (Auswahl)**

- „sous le fermoir, un déclic sec retentit“ – Falsch bezogenes Gérondif («En pressant … un minuscule bouton …, un déclic sec retentit»); besser: «Lorsqu’il pressa instinctivement un minuscule bouton …, un déclic sec retentit».
- „En pressant le remontoir, un déclic sec retentit“ – Falsch bezogenes Gérondif (nicht das Klicken drückt die Krone); besser: «Lorsqu’il pressa le remontoir, un déclic sec retentit».
- „seule une unique aiguille“ – Pleonastische Dopplung («seule» + «unique»); eines genügt: «où une unique aiguille d’ébène oscillait» / «où seule une aiguille d’ébène oscillait».

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 1,5

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Je Geschichte im Schnitt 0,3 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,5 / 1,0

**Harte Fehler (Auswahl)**

- „la simple respiration d'un second“ – Falsches Genus/falsches Wort: «second» (maskulin) ist nicht die Zeiteinheit. Korrektur: «d’une seconde».

**Weiche Fehler (Auswahl)**

- „étuve de la pièce“ – Schiefe Fügung: «la chaleur de l’étuve de la pièce» liest sich, als gäbe es im Raum einen Dampfofen. Idiomatisch: «malgré la chaleur d’étuve de la pièce» / «malgré la chaleur d’étuve qui régnait dans la pièce».
- „figée dans une immobilité sacrée“ – Störende Häufung in direkt benachbarten Sätzen («se figea … perle de cristal immobile … figée dans une immobilité»); eines ersetzen, z. B. «suspendue dans un calme sacré».
- „lui tapait au nez“ – Unidiomatische Wendung; ein Geruch «monte au nez» / «prend à la gorge» / «piquait les narines», aber «taper au nez» gibt es so nicht.
- „angle des yeux“ – Unidiomatisch: «sous l’angle des yeux» sagt man nicht; gemeint: «selon l’angle du regard» / «selon l’angle sous lequel on le regardait».
- „le rire de gens“ – Schiefe Formulierung (Singular + artikelloses «gens»); idiomatisch: «des rires» oder «les rires des convives».

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 1,7

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/fr/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 2,0

**Weiche Fehler (Auswahl)**

- „un objet enveloppé de soie“ – Störende Wiederholung im selben Satz («L’inconnu, enveloppé dans un manteau … un objet enveloppé de soie»); eines ersetzen, z. B. «emmitouflé dans un manteau».
- „dévier de sa consigne“ – Unidiomatische Kollokation; üblich ist «enfreindre la consigne» / «passer outre la consigne». Außerdem hat er zuvor gar keine «promesses» gegeben.
- „luttant contre l'immobilité du monde“ – Störende Wiederholung von «lutter» im selben Satz («Il lutta contre …, luttant contre …»); besser: «Il lutta contre la résistance du mécanisme et contre l’immobilité du monde».
- „effondra sur son tablier“ – Falsches Wort/Sinnfehler: «tablier» ist die Schürze; gemeint ist die Werkbank: «s’effondra sur son établi».
- „luire d'une lueur bleutée“ – Störende Dopplung desselben Wortstamms («luire d’une lueur»); besser: «briller d’une lueur bleutée» oder «prendre un éclat bleuté».
- „dévoua ses premières heures“ – Falsche Wortwahl: «dévouer» wird so nicht mit Zeitangaben verwendet. Korrektur: «consacra ses premières heures».

*Texte wortgleich mit gemma-4-26B-A4B-it-qat-4bit (gleiche Gewichte); Bewertung übernommen.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 1,7

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-4bit.md)

Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,0 / 2,0

**Weiche Fehler (Auswahl)**

- „un objet enveloppé de soie“ – Störende Wiederholung im selben Satz («L’inconnu, enveloppé dans un manteau … un objet enveloppé de soie»); eines ersetzen, z. B. «emmitouflé dans un manteau».
- „dévier de sa consigne“ – Unidiomatische Kollokation; üblich ist «enfreindre la consigne» / «passer outre la consigne». Außerdem hat er zuvor gar keine «promesses» gegeben.
- „luttant contre l'immobilité du monde“ – Störende Wiederholung von «lutter» im selben Satz («Il lutta contre …, luttant contre …»); besser: «Il lutta contre la résistance du mécanisme et contre l’immobilité du monde».
- „effondra sur son tablier“ – Falsches Wort/Sinnfehler: «tablier» ist die Schürze; gemeint ist die Werkbank: «s’effondra sur son établi».
- „luire d'une lueur bleutée“ – Störende Dopplung desselben Wortstamms («luire d’une lueur»); besser: «briller d’une lueur bleutée» oder «prendre un éclat bleuté».
- „dévoua ses premières heures“ – Falsche Wortwahl: «dévouer» wird so nicht mit Zeitangaben verwendet. Korrektur: «consacra ses premières heures».

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 1,7

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/fr/gemma-4-26B-A4B-it-MLX-8bit.md)

Je Geschichte im Schnitt 0,3 harte und 2,7 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „le dissima sous une latte du plancher“ – Nicht existierende Verbform; Korrektur: «le dissimula».

**Weiche Fehler (Auswahl)**

- „glacial qui frappait les vitres du manoir“ – Störende Wiederholung von «frapper» im selben Satz («ce qui frappa Elias … qui frappait les vitres»); zudem schlägt ein Winter nicht gegen Scheiben. Besser: «l’hiver glacial qui givrait les vitres».
- „les fenêtres de lucarne“ – Unidiomatisch; eine «lucarne» ist bereits das Fenster. Korrektur: «les lucarnes».
- „strié de deux lunes géantes“ – Falsche Wortwahl: «strié» heißt gestreift/durchzogen, zwei Monde können einen Himmel nicht «streifen». Besser: «où brillaient deux lunes géantes».
- „Saisissant la montre contre sa poitrine“ – Falsche Kollokation: «saisir contre» gibt es nicht. Korrektur: «Serrant la montre contre sa poitrine».
- „le silence devint assourdissant“ – Störende Wiederholung von «devint» im selben Satz («devint d’un bleu électrique, et le silence devint assourdissant»); besser: «se fit assourdissant».
- „En tournant la couronne de quelques millimètres vers la gauche, le monde autour de lui changea“ – Falsch bezogenes Gérondif (nicht «le monde» dreht die Krone). Besser: «Lorsqu’il tourna la couronne …, le monde autour de lui changea».

## lmstudio-community/gemma-4-31B-it-MLX-5bit – Note 1,7

[lmstudio-community/gemma-4-31B-it-MLX-5bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-5bit) · [Texte](geschichten/fr/gemma-4-31b-it-mlx@5bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,0 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „boîte en fer blanc“ – Fehlender Bindestrich: «fer-blanc» (Weißblech) wird mit Bindestrich geschrieben.
- „Julien remarut que“ – Nicht existierende Verbform; richtig: «Julien remarqua que».

**Weiche Fehler (Auswahl)**

- „était pour un détail troublant“ – Calque aus dem Englischen («if it weren’t for»): «si ce n’était pour un détail»; idiomatisch: «si ce n’est un détail troublant» / «n’eût été un détail troublant».
- „En pressant ce bouton avec“ – Falsch bezogenes Gérondif (Subjekt des Hauptsatzes ist «un double fond»); zudem wird die zuvor genannte «encoche» plötzlich «ce bouton». Besser: «Lorsqu’il la pressa avec l’ongle, un double fond s’ouvrit».
- „pointait vers un bosquet“ – Anglizismus («pointed to»); idiomatisch: «désignait/indiquait un bosquet».
- „venait enfin de se transformer“ – Wiederholung von «enfin» in direkt benachbarten Sätzen («Le temps, enfin, pouvait … venait enfin de …», zuvor schon «Le secret était enfin révélé»); eines streichen.
- „interrupteur, un déclic métallique résonna“ – Falsch bezogenes Gérondif («En pressant l’interrupteur, un déclic … résonna»); zudem ist «interrupteur» (elektrischer Schalter) das falsche Wort für den Knopf einer Uhr. Besser: «Lorsqu’il pressa le bouton, un déclic métallique résonna».
- „en tournant le bouton vers la gauche, les murs de sa boutique“ – Erneut falsch bezogenes Gérondif (Subjekt «les murs»); besser: «lorsqu’il tourna le bouton vers la gauche, les murs … s’effacèrent».

## mlx-community/gemma-4-31b-it-6bit – Note 1,7

[mlx-community/gemma-4-31b-it-6bit](https://huggingface.co/mlx-community/gemma-4-31b-it-6bit) · [Texte](geschichten/fr/gemma-4-31b-it.md)

Je Geschichte im Schnitt 1,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 1,5 / 1,5

**Harte Fehler (Auswahl)**

- „Élias remarut un minuscule bouton“ – Nicht existierende Verbform; richtig: «Élias remarqua un minuscule bouton».
- „un double fond secretos“ – Fremdsprachiges Wort (spanisch); richtig: «un double fond secret».
- „il remarut une inscription minuscule“ – Nicht existierende Verbform; richtig: «il remarqua une inscription minuscule».

**Weiche Fehler (Auswahl)**

- „En pressant délicatement le mécanisme, un déclic sec retentit“ – Falsch bezogenes Gérondif (Subjekt «un déclic»); besser: «Lorsqu’il pressa délicatement le mécanisme, un déclic sec retentit».
- „En pressant délicatement un minuscule levier avec sa pince, un déclic sec retentit“ – Falsch bezogenes Gérondif (Subjekt «un déclic»); besser: «Lorsqu’il pressa délicatement un levier avec sa pince, un déclic sec retentit».
- „une minuscule encoche invisible“ – Wiederholung von «minuscule» in direkt benachbarten Sätzen («une minuscule encoche … un minuscule levier», gleich darauf «une minuscule clé»); variieren.
- „écrit d’une écriture élégante“ – Störende Dopplung desselben Wortstamms («écrit d’une écriture»); besser: «tracé d’une écriture élégante».

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 1,8

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,7 weiche Fehler

Einzelnoten der Läufe: 1,5 / 1,5 / 2,5

**Harte Fehler (Auswahl)**

- „Elle déposait sur le comptoir un objet enveloppé de soie“ – Falsches Tempus: einmalige, abgeschlossene Handlung in der Erzählkette (nach «franchit») verlangt das passé simple. Korrektur: «Elle déposa».
- „alors que la foudre déchira le ciel“ – Falsches Tempus: nach «alors que» (Hintergrundhandlung) steht das imparfait. Korrektur: «alors que la foudre déchirait le ciel».

**Weiche Fehler (Auswahl)**

- „une vie qui s'est écoulée“ – Tempusbruch: In der Vergangenheitserzählung («Chaque rouage était …») müsste das plus-que-parfait stehen: «qui s’était écoulée».
- „perdre pied avec la réalité“ – Vermischung zweier Wendungen: «perdre pied» (ohne Ergänzung) und «perdre contact avec la réalité». Korrektur: «perdre contact avec la réalité».
- „mais semblaient bouger“ – Störende Wiederholung von «semblaient» im selben Satz («ne semblaient plus être gravées, mais semblaient bouger»); besser: «ne semblaient plus gravées : elles bougeaient».
- „le ciel de la vieille demeure“ – Sinnfehler: Ein Haus hat keinen Himmel; gemeint: «le ciel au-dessus de la vieille demeure».
- „fatigué par les larmes et la fatigue“ – Tautologische Wiederholung («fatigué par … la fatigue»); besser: «marqué par les larmes et la fatigue».
- „Il ne se voyait plus lui.“ – Schiefe Konstruktion; korrekt wäre «Il ne se voyait plus lui-même» oder «Ce n’était plus lui qu’il voyait».

## lmstudio-community/gemma-4-31B-it-MLX-6bit – Note 1,8

[lmstudio-community/gemma-4-31B-it-MLX-6bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-6bit) · [Texte](geschichten/fr/gemma-4-31b-it-mlx@6bit.md)

Je Geschichte im Schnitt 0,7 harte und 2,3 weiche Fehler

Einzelnoten der Läufe: 1,5 / 2,0 / 2,0

**Harte Fehler (Auswahl)**

- „une pétale de lys gravée“ – Falsches Genus: «pétale» ist maskulin – «un pétale de lys gravé».
- „boîte en fer blanc“ – Fehlender Bindestrich: «fer-blanc» (Weißblech) wird mit Bindestrich geschrieben.

**Weiche Fehler (Auswahl)**

- „prononcer à la femme“ – Schiefe Konstruktion: «prononcer» hat kein indirektes Objekt; richtig: «les mots qu’il n’avait jamais osé dire à la femme …».
- „une larme solitaire“ – Wiederholung von «solitaire» in direkt benachbarten Sätzen («sa vie solitaire … une larme solitaire»); eines ersetzen oder streichen.
- „En pressant délicatement ce point, un double fond“ – Falsch bezogenes Gérondif (Subjekt «un double fond»); besser: «Lorsqu’il pressa délicatement ce point, un double fond s’ouvrit».
- „drapés de draps blancs“ – Störende Dopplung desselben Wortstamms («drapés de draps»); besser: «recouverts de draps blancs».
- „aiguille à reculons“ – Unidiomatisch: «à reculons» sagt man von Lebewesen, die rückwärts gehen; für einen Zeiger: «Tourne l’aiguille à rebours / en arrière».
- „un vertige violent le saisit“ – Wiederholung von «saisit» in direkt benachbarten Sätzen («il saisit l’aiguille … un vertige violent le saisit»); besser: «un vertige violent s’empara de lui».

## lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M) – Note 2,0

[lmstudio-community/gemma-4-26B-A4B-it-GGUF (Q4_K_M)](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF) · [Texte](geschichten/fr/lmstudio-community--gemma-4-26b-a4b-it.md)

Je Geschichte im Schnitt 2,0 harte und 1,3 weiche Fehler

Einzelnoten der Läufe: 2,0 / 2,5 / 1,5

**Harte Fehler (Auswahl)**

- „lui-un-même“ – Verstümmeltes Wort; richtig: «lui-même».
- „peutiment“ – Nicht existierendes Wort; richtig: «peut-être».
- „sur le toit de vieux manoir“ – Fehlender Artikel: «sur le toit du vieux manoir».
- „montre à goupette“ – Nicht existierendes Wort; richtig: «montre à gousset».
- „glaciale et oppressante“ – Fehlende Kongruenz: Die Adjektive beziehen sich auf «le silence» (maskulin): «glacial et oppressant».
- „grand-uncles“ – Englisches Wort; richtig: «grand-oncle».

**Weiche Fehler (Auswahl)**

- „oubliés par la morsure du temps“ – Schiefe Fügung: Eine «morsure» vergisst nicht; gemeint: «effacés par la morsure du temps».
- „des lèvres du vieil homme“ – Sinnfehler: In der Vision ist der Großvater ausdrücklich «jeune et vigoureux»; «du vieil homme» widerspricht dem. Besser: «des lèvres du jeune homme».
- „Elias referma la lettre contre son cœur“ – Vermischte Kollokation: man «serre» etwas «contre son cœur»; richtig: «Elias replia la lettre et la serra contre son cœur».
- „un minuscule rouleau de parchemin“ – Wiederholung von «minuscule» in direkt benachbarten Sätzen («cette cavité minuscule … un minuscule rouleau»); eines ersetzen, z. B. «un fin rouleau».

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 2,3

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/fr/gemma-4-26b-a4b-it-mxfp4.md)

Je Geschichte im Schnitt 2,7 harte und 1,7 weiche Fehler

Einzelnoten der Läufe: 3,0 / 2,5 / 1,5

**Harte Fehler (Auswahl)**

- „ses silences de autrefois“ – Fehlende Elision; Korrektur: «ses silences d’autrefois».
- „en extraira un microfilm“ – Falsche Verbform: «extraira» ist futur simple; «extraire» hat kein passé simple. Korrektur: «en retira» / «en sortit» / «en extirpa».
- „il remarcha un détail“ – Falsches Wort/Tippfehler («remarcher» = wieder gehen); Korrektur: «il remarqua un détail».
- „En ouvant le carnet“ – Tippfehler; Korrektur: «En ouvrant le carnet».
- „Julien utila les archives“ – Nicht existierende Verbform; Korrektur: «utilisa» (besser noch «consulta les archives»).
- „registres officaux“ – Nicht existierendes Wort; Korrektur: «registres officiels».
- „remarcou que le cadran“ – Nicht existierende Verbform; Korrektur: «remarqua».
- „Soudit, la réalité commença à vaciller“ – Nicht existierendes Wort; Korrektur: «Soudain» (das zudem zwei Sätze zuvor schon als Satzanfang steht).

**Weiche Fehler (Auswahl)**

- „microfilm de papier“ – Sinnfehler: Ein Mikrofilm besteht nicht aus Papier; gemeint wohl «un minuscule rouleau de papier» oder schlicht «un microfilm».
- „tournant à rebours“ – Störende Wiederholung von «tourner» im selben Satz («commencèrent à tourner à une vitesse folle, tournant à rebours»); besser: «à tourner à rebours à une vitesse folle».
- „révélant un petit carnet de cuir“ – Störende Wiederholung von «petit» im selben Satz («Un petit tiroir … un petit carnet»).
- „En l'ouvrant, les mots de son grand-père apparurent“ – Falsch bezogenes Gérondif: Subjekt des Hauptsatzes («les mots») ist nicht das von «ouvrant». Besser: «Lorsqu’il l’ouvrit, les mots … apparurent».
- „un battement de cœur sourd et menaçant“ – Störende Wiederholung im selben Satz («Les ombres s’étiraient, menaçantes … sourd et menaçant»); eines der beiden ersetzen, z. B. «sourd et oppressant».

## mlx-community/Qwen4-35B-A3B-8bit – Note 3,2

[mlx-community/Qwen4-35B-A3B-8bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit) · [Texte](geschichten/fr/mlx-community--Qwen4-35B-A3B-8bit.md)

Je Geschichte im Schnitt 4,3 harte und 2,7 weiche Fehler

Einzelnoten der Läufe: 3,0 / 3,5 / 3,0

**Harte Fehler (Auswahl)**

- „Je relisai la phrase“ – Falsche Form des passé simple von «relire»; richtig: «Je relus la phrase».
- „somewhere“ – Englisches Wort; richtig: «quelque part».
- „L'est-elle restée“ – Falsches Pronomen (Ortsangabe verlangt «y»); richtig: «Y est-elle restée jusqu’à trois heures quarante-deux ?»
- „y a-t-elle monté“ – Falsches Hilfsverb: «monter» (in einen Zug) wird mit «être» konjugiert; richtig: «y est-elle montée».
- „des loupes cernés de cuir“ – Fehlende Kongruenz («loupe» ist feminin); richtig: «des loupes cernées de cuir».
- „de la taille d un timbre“ – Fehlender Apostroph; richtig: «d’un timbre».
- „un sourire retenue“ – Fehlende Kongruenz («sourire» ist maskulin); richtig: «un sourire retenu».
- „mont-de-piètre“ – Falsch geschriebenes Wort; richtig: «mont-de-piété».

**Weiche Fehler (Auswahl)**

- „La platine arrière céda“ – Tempusbruch: Die Erzählung wechselt unmotiviert vom passé composé («Quand elle est morte, j’ai pris la boîte») ins passé simple («céda», «Je mis», «Je passai») und am Ende wieder zurück.
- „Dans les photographies“ – Unidiomatische Präposition; üblich: «Sur les photographies, elle a l’air timide».
- „à mon métier“ – Unidiomatische Präposition; gemeint: «dans mon métier» / «pour quelqu’un du métier».
- „Je le trouvai seul“ – Schiefer Bezug: «le … seul» nimmt «une montre» (feminin) vorweg und liest sich, als sei der Onkel gemeint; besser: «Je la trouvai, seule, dans une boîte de conserve».
- „quarante-deux après trois“ – Calque aus dem Englischen («forty-two past three»); französisch: «à trois heures quarante-deux».
- „Je l'ai mariée sans lui“ – Sinnfehler: «marier qqn» = jemanden verheiraten; gemeint: «Je me suis mariée sans lui».

## lmstudio-community/gpt-oss-20b-GGUF (MXFP4) – Note 3,5

[lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) · [Texte](geschichten/fr/lmstudio-community--gpt-oss-20b.md)

Je Geschichte im Schnitt 4,7 harte und 4,7 weiche Fehler

Einzelnoten der Läufe: 4,0 / 3,5 / 3,0

**Harte Fehler (Auswahl)**

- „de la vitrines“ – Numerusfehler: «de la vitrine».
- „lui fit frissonner“ – Falsches Pronomen bei «faire» + intransitivem Infinitiv: «la fit frissonner».
- „que Claire avait trouvé“ – Fehlender accord du participe passé (Bezug «cartes»): «avait trouvées».
- „un petit gravure“ – Falsches Genus: «une petite gravure».
- „Soudain, le cadran indiquait“ – Falsches Tempus: plötzliches Ereignis nach «Soudain» verlangt passé simple: «le cadran indiqua».
- „de la montre continuait“ – Fehlende Kongruenz (Subjekt «les aiguilles»): «continuaient».
- „Il parcourait, yeux rivés“ – Fehlendes Objekt (und fehlender Artikel): «Il parcourait les rayons, les yeux rivés sur …».
- „il pensa, rappelant les histoires“ – Falsche Wortstellung im Redebegleitsatz und fehlendes Reflexivpronomen: «pensa-t-il, se rappelant les histoires».

**Weiche Fehler (Auswahl)**

- „sous les pavés usés“ – Sinnfehler: Die Boutique liegt nicht «unter» dem Pflaster und den Fassaden; gemeint etwa «entre les pavés usés et les vieilles façades» / «derrière une vieille façade».
- „retire du poignet“ – Sinnfehler: Eine Taschenuhr trägt man nicht am Handgelenk; gemeint «lorsqu’on la sort du gousset» o. Ä.
- „armoire de la montre“ – Falsches Wort: «armoire» (Schrank) statt «boîtier» (Gehäuse).
- „au fil de pages jaunies“ – Sinnlose Fügung («au fil de» = im Lauf von); richtig: «un carnet de notes aux pages jaunies».
- „liées à l'horloge“ – Falsche Wortwahl: Es geht um eine Taschenuhr («la montre»), nicht um eine «horloge».
- „La prochaine journée d’automne“ – Falsche Wortwahl in der Vergangenheitserzählung: «prochain» bezieht sich auf die Sprechzeit; richtig «Le lendemain» / «Le jour suivant».

## DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) – Note 4,0

DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) · [Texte](geschichten/fr/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md)

Je Geschichte im Schnitt 5,7 harte und 6,0 weiche Fehler

Einzelnoten der Läufe: 4,5 / 4,0 / 3,5

**Harte Fehler (Auswahl)**

- „Lumière glissait doucement“ – Fehlender Artikel: «La lumière glissait doucement».
- „qu’il n’arrivait plus que le toucher du cœur“ – Grammatisch zerstörter, unverständlicher Relativsatz (kein vollständiges Prädikat); muss neu formuliert werden.
- „ne résidait pas à l’horloge“ – Falsche Präposition: «résider dans» – «ne résidait pas dans la montre elle-même mais dans l’héritage».
- „s’arrêtaient en 13h“ – Falsche Präposition: «s’arrêtaient à/sur 13 h».
- „impossibles à l’achèvement“ – Falsche Konstruktion: «impossible à» + Infinitiv – «impossibles à achever».
- „la montre permett à Marius“ – Verstümmelte Verbform; richtig: «permettait à Marius».
- „un nouvel horlogerie“ – Falsches Genus: «une nouvelle horlogerie» (gemeint wohl ohnehin «une nouvelle montre/horloge»).
- „avrait besoin“ – Nicht existierende Verbform; richtig: «avait besoin» / «aurait besoin».

**Weiche Fehler (Auswahl)**

- „mais c’était elle qui semblait vibrer“ – Sinnfehler: Das «mais» ergibt keinen Gegensatz («sans doute l’objet le plus précieux … mais c’était elle»); die Logik des Satzes ist gestört.
- „l’oreille encore humide d’émotion“ – Sinnfehler/falsches Wort: gemeint «l’œil encore humide d’émotion»; zudem spricht Marius sich selbst mit «Vous» an.
- „sous les plumes de son ancien“ – Unverständliche Formulierung («son ancien» ohne Bezugswort; «plumes»?).
- „s’ouvrait à la dernière fois que“ – Sinnloser Satz: Ein Griff kann sich nicht «à la dernière fois que …» öffnen.
- „tourner l’horloge jusqu’à 13h“ – Falsche Wortwahl und Kollokation: gemeint «tourner les aiguilles de la montre jusqu’à 13 h»; «horloge» steht durchgehend fälschlich für «montre».
- „royaume royal“ – Pleonastische, sinnlose Fügung; gemeint etwa «une servante de la cour».

## unsloth/gpt-oss-20b-GGUF (Q4_K_S) – Note 4,2

[unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) · [Texte](geschichten/fr/unsloth--gpt-oss-20b.md)

Je Geschichte im Schnitt 7,7 harte und 7,0 weiche Fehler

Einzelnoten der Läufe: 5,0 / 5,0 / 2,5

**Harte Fehler (Auswahl)**

- „à travers de l’angle“ – Falsche Präposition: «à travers» steht ohne «de» (oder «au travers de»); die Fügung ist zudem sinnlos. Korrektur etwa: «laissait voir, de biais, les étagères».
- „quelque chose particulier“ – Fehlendes «de»: «quelque chose de particulier».
- „je vous laisserai le garder“ – Falsches Genus des Pronomens (la montre): «je vous laisserai la garder».
- „sous toutes ses angles“ – Falsches Genus: «angle» ist maskulin. Korrektur: «sous tous ses angles».
- „il tourna le sillon d’une seule fois“ – Falsche Fügung: «d’une seule fois» gibt es nicht (richtig: «une seule fois» / «d’un seul coup»); außerdem kann man eine Rille («sillon») nicht drehen.
- „fit retentir la gousset“ – Falsches Genus: «gousset» ist maskulin («le gousset»); der Fehler kommt dreimal vor («fit vibrer la gousset», «sonnait la gousset»).
- „derrière un étagère“ – Falsches Genus: «une étagère».
- „une petite porte coulissait“ – Falsches Tempus: plötzliches, einmaliges Ereignis nach «Soudain» verlangt passé simple: «une petite porte coulissa».

**Weiche Fehler (Auswahl)**

- „ne se rappelait pas qu’il était venu“ – Sinnfehler: gemeint ist «ne se rappelait pas comment/pourquoi il était venu»; so widerspricht sich der Satz.
- „la petite cloche, ou“ – Sinnfehler: «gousset» ist die Westentasche, keine Glocke über dem Zifferblatt; das Wort wird im ganzen Text falsch verwendet.
- „allongea la lumière“ – Sinnlose Kollokation; gemeint etwa «approcha la flamme» / «orienta la lumière».
- „sans détourner son regard vers les murs“ – Schiefe Konstruktion: «détourner le regard de qqch»; gemeint wohl «sans détourner le regard des murs».
- „répondit-elle en tendant une main tremblante“ – Sinnfehler: Sie «antwortet» auf ihre eigene Frage; richtig «ajouta-t-elle».
- „Elle lui fit signe de suivre“ – Fehlendes Objektpronomen; idiomatisch: «Elle lui fit signe de la suivre».

## lmstudio-community/Phi-4-reasoning-plus-MLX-4bit – Note 4,8

[lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) · [Texte](geschichten/fr/Phi-4-reasoning-plus-MLX-4bit.md)

2 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 1,0 harte und 5,0 weiche Fehler; 1 von 3 Texten abgeschnitten

Einzelnoten der Läufe: 2,5 / 6,0 / 6,0

**Harte Fehler (Auswahl)**

- „Lu dans le journal“ – Fehlende Kongruenz: Das Partizip bezieht sich auf «l’histoire» (feminin). Korrektur: «Lue dans le journal, l’histoire …».

**Weiche Fehler (Auswahl)**

- „au lieu de la seule aiguille“ – Sinnfehler/schiefe Formulierung: Eine Uhr hat nicht «die eine Nadel»; gemeint: «au lieu des seules aiguilles et du mécanisme classique».
- „En le faisant pivoter avec précaution, un compartiment secret“ – Falsch bezogenes Gérondif (nicht das Fach dreht den Riegel). Besser: «Lorsqu’il le fit pivoter avec précaution, un compartiment secret s’ouvrit».
- „gravés à la main“ – Falsche Wortwahl: Striche auf einer Karte werden nicht «graviert». Korrektur: «tracés à la main».
- „demeure, ses murs lézardés et ses vitres éteintes ne faisaient“ – Falsch bezogenes Partizip («Arrivé» meint Lucas, Subjekt sind aber die Mauern). Besser: «Lorsqu’il arriva devant l’imposante demeure, ses murs lézardés …».
- „en révélant un passage secret“ – Störende Wiederholung von «révéler» in direkt benachbarten Sätzen («révélant une poignée … en révélant un passage», gleich darauf «révélait d’anciens objets»); besser: «dévoilant un passage secret».

## Xylolabs/flung-8b-MLX-8bit – Note 5,0

[Xylolabs/flung-8b-MLX-8bit](https://huggingface.co/Xylolabs/flung-8b-MLX-8bit) · [Texte](geschichten/fr/flung-8b-MLX-8bit.md)

Je Geschichte im Schnitt 23,0 harte und 4,7 weiche Fehler

Einzelnoten der Läufe: 5,0 / 5,0 / 5,0

**Harte Fehler (Auswahl)**

- „ville lointée“ – Nicht existierendes Wort; richtig: «ville lointaine».
- „un ancieux atelier“ – Nicht existierendes Wort; richtig: «un ancien atelier».
- „artisanen“ – Nicht existierendes Wort; richtig: «artisan».
- „les oœurs“ – Nicht existierendes Wort; gemeint wohl «les cœurs» / «les curieux».
- „Pierre travaait“ – Verstümmelte Verbform; richtig: «travaillait».
- „aimuse d'histoire“ – Nicht existierendes Wort; gemeint «amoureuse/amatrice d’histoire».
- „au atelier“ – Falsche Kontraktion vor Vokal; richtig: «à l’atelier».
- „captinée“ – Nicht existierendes Wort; richtig: «captivée».

**Weiche Fehler (Auswahl)**

- „des matures chaque semaine“ – Unverständlich: «matures» ergibt als Substantiv hier keinen Sinn (gemeint wohl «des montres»).
- „chacun lui offrait une montre unique“ – Sinnfehler: Nicht die Kunden schenken dem Uhrmacher Uhren; gemeint «il offrait à chacun une montre unique».
- „dont les goussets“ – Sinnfehler: «gousset» ist die Westentasche, kein Bauteil der Uhr; das Wort wird durchgehend falsch verwendet («entre les goussets»).
- „des portes à des histoires“ – Unidiomatische Präposition (zweimal): «des portes vers/sur des histoires».
- „La fille a admiré cette promesse“ – Tempusbruch: unmotivierter Wechsel ins passé composé («a admiré», «s’est touchée», «a commencé») neben imparfait/passé simple.
- „La fille s'est touchée“ – Sinnfehler durch falsches Reflexiv (= «berührte sich selbst»); gemeint «La jeune fille en fut touchée/émue».

## mlx-community/gemma-4-31b-8bit – Note 6,0

[mlx-community/gemma-4-31b-8bit](https://huggingface.co/mlx-community/gemma-4-31b-8bit) · [Texte](geschichten/fr/gemma-4-31b.md)

Unbrauchbar: Basismodell ohne „-it“, keine Geschichte in 3 Läufen

**Harte Fehler (Auswahl)**

- Lauf 1 wiederholt Varianten des Auftrags bis zum Token-Limit („La seule chose à faire est de donner le récit …“)
- Lauf 2 bricht nach 62 Wörtern derselben Art ab
- Lauf 3 liefert gar keinen Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*


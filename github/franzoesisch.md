# Französisch

Jede Geschichte wurde blind geprüft, also ohne Kenntnis des Modells: Ein KI-Lektor (Claude) hat je Text harte Fehler (Grammatik, Rechtschreibung, erfundene Wörter, fremde Schriftzeichen) und weiche Fehler (schiefe Wortwahl, Sinnfehler, Wortwiederholung, Tempusbruch) mit wörtlichem Zitat erfasst. Handlung und Stil zählen nicht. Aus der Fehlerzahl errechnet `noten.py` nach festem Schlüssel die Note je Text (Punkte = harte + 0,5 × weiche Fehler; bis 0,5 Punkte Note 1,0, bis 1,5 → 1,5, bis 2,5 → 2,0, bis 4 → 2,5, bis 5,5 → 3,0, bis 7,5 → 3,5, bis 10 → 4,0, bis 13 → 4,5, darüber 5,0). Ein Lauf ohne sichtbaren Text zählt als 6,0; ein abgeschnittener Text wird nur nach der vorhandenen Sprache benotet. Die Modellnote ist der Mittelwert der drei Läufe. Drei Texte sind eine kleine Stichprobe, und kein Mensch hat die Befunde gegengelesen: Unterschiede von wenigen Zehnteln sind nicht belastbar.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 1,3 | Je Geschichte im Schnitt 0,3 harte und 1,3 weiche Fehler | 86,7 | [Texte](geschichten/fr/gemma-4-26b-a4b-it-4bit.md) |
| 2 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,3 | Je Geschichte im Schnitt 0,7 harte und 0,7 weiche Fehler | 9,1 | [Texte](geschichten/fr/gemma-4-31B-it-MLX-8bit.md) |
| 3 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 1,5 | Je Geschichte im Schnitt 0,3 harte und 1,7 weiche Fehler | 25,0 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 4 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 77,5 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 5 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 1,7 | Je Geschichte im Schnitt 0,0 harte und 3,0 weiche Fehler | 77,5 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-4bit.md) |
| 6 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 1,7 | Je Geschichte im Schnitt 0,3 harte und 2,7 weiche Fehler | 60,3 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 7 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 1,8 | Je Geschichte im Schnitt 0,7 harte und 2,7 weiche Fehler | 85,2 | [Texte](geschichten/fr/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 8 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 2,3 | Je Geschichte im Schnitt 2,7 harte und 1,7 weiche Fehler | 82,7 | [Texte](geschichten/fr/gemma-4-26b-a4b-it-mxfp4.md) |
| 9 | [lmstudio-community/Phi-4-reasoning-plus-MLX-4bit](https://huggingface.co/lmstudio-community/Phi-4-reasoning-plus-MLX-4bit) | 4,8 | 2 von 3 Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt 1,0 harte und 5,0 weiche Fehler; 1 von 3 Texten abgeschnitten | 0,0 | [Texte](geschichten/fr/Phi-4-reasoning-plus-MLX-4bit.md) |
| 10 | [unsloth/gpt-oss-20b-GGUF (Q4_K_S)](https://huggingface.co/unsloth/gpt-oss-20b-GGUF) | – |  | 58,9 | [Texte](geschichten/fr/unsloth--gpt-oss-20b.md) |
| 11 | [lmstudio-community/gpt-oss-20b-GGUF (MXFP4)](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF) | – |  | 58,5 | [Texte](geschichten/fr/lmstudio-community--gpt-oss-20b.md) |
| 12 | DavidAU/openai-gpt-oss-20b-light-uncensored-neo-imatrix (Q5_1) | – |  | 31,3 | [Texte](geschichten/fr/openai-gpt-oss-20b-light-uncensored-neo-imatrix.md) |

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


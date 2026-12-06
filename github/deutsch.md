# Deutsch

Bewertet wird jede Geschichte auf Grammatik, Wortwahl, Rechtschreibung und Stil. Grundlage sind drei Texte je Modell und Sprache; das ist eine kleine Stichprobe, die Noten sind deshalb als Tendenz zu lesen.

| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |
|---|---|:---:|---|---:|---|
| 1 | [lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) | 1,7 | Sauberstes Deutsch im Feld, aber sehr langsam | 6,6 | [Texte](geschichten/de/gemma-4-31B-it-MLX-8bit.md) |
| 2 | [lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) | 2,0 | Gutes Deutsch, nur kleine Schnitzer | 48,9 | [Texte](geschichten/de/gemma-4-26B-A4B-it-QAT-MLX-4bit.md) |
| 3 | [mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) | 2,0 | Gutes Deutsch, nur kleine Schnitzer | 48,2 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-4bit.md) |
| 4 | [mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) | 2,3 | Gutes Deutsch, denkt aber erst lange auf Englisch nach | 12,8 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md) |
| 5 | [zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) | 2,7 | Ordentlich, einige Wortfehler; denkt vorab und ist langsam | 3,7 | [Texte](geschichten/de/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine.md) |
| 6 | [mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) | 3,0 | Flüssig, aber mit Sinnfehler und fremdem Schriftzeichen | 49,5 | [Texte](geschichten/de/gemma-4-26b-a4b-it-4bit.md) |
| 7 | [lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) | 3,0 | Schöner Stil, aber mehrere Grammatikfehler | 39,2 | [Texte](geschichten/de/gemma-4-26B-A4B-it-MLX-8bit.md) |
| 8 | [ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) | 3,3 | Lesbar, aber Tippfehler und falsche Verbformen | 49,5 | [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md) |
| 9 | [mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) | 3,3 | Gute Ideen, aber gehäuft Kasus- und Satzbaufehler | 39,9 | [Texte](geschichten/de/gemma-4-26b-a4b-it-mxfp4.md) |
| 10 | [mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) | 6,0 | Unbrauchbar: Basismodell ohne „-it“, liefert Wortsalat | 25,8 | [Texte](geschichten/de/gemma-4-26b-a4b-mxfp4.md) |

Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.

## lmstudio-community/gemma-4-31B-it-MLX-8bit – Note 1,7

[lmstudio-community/gemma-4-31B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-8bit) · [Texte](geschichten/de/gemma-4-31B-it-MLX-8bit.md)

Sauberstes Deutsch im Feld, aber sehr langsam

**Stärken**

- Natürlicher Satzbau, stimmige Wortwahl, keine Tippfehler
- Runde, abgeschlossene Handlung

**Gefundene Fehler**

- „Drehe den Kronrad“ – falsches Genus (das Kronrad; üblich wäre „die Krone“)
- „es gäbe keinen mechanischen Defekt“ – in indirekter Rede korrekt „es gebe“
- „das ferne Klingen von Pferdehufen“ – schiefe Wortwahl (Klappern)

## lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – Note 2,0

[lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-QAT-MLX-4bit.md)

Gutes Deutsch, nur kleine Schnitzer

**Stärken**

- Keine harten Grammatik- oder Rechtschreibfehler
- Bildhafte, flüssige Sprache

**Gefundene Fehler**

- „Er hatte sie bereits mehrfach versucht, aufzuziehen“ – verunglückter Satzbau (richtig: „Er hatte bereits mehrfach versucht, sie aufzuziehen“)
- „das Rad leistete keinen Widerstand“ – gemeint ist die Krone
- „Das Prasseln des Regens … blieb mitten im Fall stehen“ – schiefes Bild (ein Geräusch fällt nicht)

*Bei gleichem Seed wortgleich mit mlx-community/gemma-4-26B-A4B-it-qat-4bit – offenbar dieselben Gewichte.*

## mlx-community/gemma-4-26B-A4B-it-qat-4bit – Note 2,0

[mlx-community/gemma-4-26B-A4B-it-qat-4bit](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-4bit.md)

Gutes Deutsch, nur kleine Schnitzer

**Stärken**

- Keine harten Grammatik- oder Rechtschreibfehler
- Bildhafte, flüssige Sprache

**Gefundene Fehler**

- „Er hatte sie bereits mehrfach versucht, aufzuziehen“ – verunglückter Satzbau
- „das Rad leistete keinen Widerstand“ – gemeint ist die Krone
- „Das Prasseln des Regens … blieb mitten im Fall stehen“ – schiefes Bild

*Bei gleichem Seed wortgleich mit lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit – offenbar dieselben Gewichte.*

## mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned – Note 2,3

[mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned](https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned.md)

Gutes Deutsch, denkt aber erst lange auf Englisch nach

**Stärken**

- Flüssiger, stimmungsvoller Text
- Korrekter Genitiv („anstatt des gewohnten mechanischen Tickens“)

**Gefundene Fehler**

- „eine Schönheit, die ihn den Atem raubte“ – falscher Kasus (ihm)
- „etwas, das Elias nicht wusste“ – falsches Verb (kannte)
- „Neugierig, fast unwissend“ – unpassende Wortwahl
- Der Zettel wird gefunden, sein Inhalt aber nie verraten

*Schreibt vor der Geschichte über 2000 Denk-Token. Mit dem Limit von 1500 Token kam im ersten Versuch gar kein sichtbarer Text; gewertet ist der Versuch mit 4000 Token.*

## zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine – Note 2,7

[zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine](https://huggingface.co/zecanard/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine) · [Texte](geschichten/de/gemma-4-31b-it-uncensored-heretic-ara-MLX-6bit-int6-affine.md)

Ordentlich, einige Wortfehler; denkt vorab und ist langsam

**Stärken**

- Klarer Aufbau, guter Brieftext

**Gefundene Fehler**

- „Die Uhr war stillgelegt“ – falsches Wort (stehen geblieben)
- „Die Zeiger verharren starr“ – Tempusbruch (verharrten)
- „Museum der Stillstille“ – erfundenes Wort

*Im ersten Versuch nach 1500 Token mitten im Satz abgeschnitten, weil rund die Hälfte für Denk-Token draufging.*

## mlx-community/gemma-4-26b-a4b-it-4bit – Note 3,0

[mlx-community/gemma-4-26b-a4b-it-4bit](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit) · [Texte](geschichten/de/gemma-4-26b-a4b-it-4bit.md)

Flüssig, aber mit Sinnfehler und fremdem Schriftzeichen

**Stärken**

- Dichte Atmosphäre, klare Handlung

**Gefundene Fehler**

- „Herr Kaltмann“ – ein kyrillisches „м“ mitten im Namen
- „In den folgenden Tagen konnte Elias nicht an die Uhr denken“ – sagt das Gegenteil des Gemeinten
- „Das Grollen des Donners erstarrte zu einem dumpfen Grollen“ – Wortwiederholung
- „das Gesicht der Uhr“ – Anglizismus (Zifferblatt)
- „mit ungebrochener Geschwindigkeit“, „seine Haut feiner“ – schiefe Wortwahl

## lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit – Note 3,0

[lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit](https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-MLX-8bit.md)

Schöner Stil, aber mehrere Grammatikfehler

**Stärken**

- Die literarisch stärkste Idee der 26B-Varianten

**Gefundene Fehler**

- „eine Frau in einen tiefblauen Mantel“ – falscher Kasus (einem)
- „widersetzte jeder Logik“ – fehlendes „sich“
- „Spiralfederbalancier“ – erfundenes Wort
- „der unaufhaltsamen vergehenden Zeit“ – richtig „unaufhaltsam vergehenden“
- „aus weißem Emaille“ – falsches Genus (weißer Emaille / weißem Email)

## ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit – Note 3,3

[ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit](https://huggingface.co/ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit) · [Texte](geschichten/de/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit.md)

Lesbar, aber Tippfehler und falsche Verbformen

**Stärken**

- Schlüssige Handlung mit Dialog

**Gefundene Fehler**

- „Schreibtlampe“ – Tippfehler (Schreibtischlampe)
- „Als er den Verschluss mit dem Fingernagel aufsprang“ – falsches Verb (aufspringen ließ)
- „bis es zu einem donnernden Grollen anschwang“ – falsche Verbform (anschwoll)
- „ein Geschenk, das er nur richtig zu lesen wusste“ – gemeint: „lesen lernen musste“

## mlx-community/gemma-4-26b-a4b-it-mxfp4 – Note 3,3

[mlx-community/gemma-4-26b-a4b-it-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4) · [Texte](geschichten/de/gemma-4-26b-a4b-it-mxfp4.md)

Gute Ideen, aber gehäuft Kasus- und Satzbaufehler

**Stärken**

- Originelles Zifferblatt-Motiv, guter Schluss

**Gefundene Fehler**

- „Anstatt des vertrauten Klicken“ – fehlendes Genitiv-s (Klickens)
- „mit dichten Efeu bedeckt“ – falscher Kasus (dichtem)
- „das Alter, in dem er würde sterben“ – falsche Wortstellung (sterben würde)
- „das Kind, … das lachend durch den Regen rennt“ – Tempusbruch
- „jedes Buch hatte seinen Platz, jede Teetasse ihren festen Platz“ – Wortwiederholung

## mlx-community/gemma-4-26b-a4b-mxfp4 – Note 6,0

[mlx-community/gemma-4-26b-a4b-mxfp4](https://huggingface.co/mlx-community/gemma-4-26b-a4b-mxfp4) · [Texte](geschichten/de/gemma-4-26b-a4b-mxfp4.md)

Unbrauchbar: Basismodell ohne „-it“, liefert Wortsalat

**Gefundene Fehler**

- Wiederholt zuerst die Anweisung in Varianten und endet dann in einer Endlosschleife („KERN_WAT_WAT_WAT…“)
- Keine Geschichte, kein zusammenhängender deutscher Text

*Kein Fehler der Quantisierung: Dem Modell fehlt das Instruktions-Training („-it“), es ist nicht für Chat-Anfragen gedacht.*


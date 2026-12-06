#!/usr/bin/env python3
"""Rechnet die Fehlerlisten der Blindprüfung in Noten um und schreibt bewertung/<sprache>.json.

Eingabe:  bewertung/pruefung/<sprache>/<teil>.json  (Fehlerlisten je anonymisiertem Text T01, T02, …)
          bewertung/blind-zuordnung.json            (Text -> Modell und Lauf)
Ausgabe:  bewertung/<sprache>.json                  (Note, Kurzurteil und Fehlerbeispiele je Modell)

Notenschlüssel je Geschichte: Punkte = harte Fehler + 0,5 x weiche Fehler.
"""
import glob
import json
import os
import statistics

ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ["de", "en", "it", "fr", "es"]
# (Punkte bis einschließlich, Note)
SCALE = [(0.5, 1.0), (1.5, 1.5), (2.5, 2.0), (4.0, 2.5), (5.5, 3.0), (7.5, 3.5), (10.0, 4.0), (13.0, 4.5)]
# Modelle mit nachweislich identischen Texten (gleiche Gewichte): Bewertung wird übernommen
SAME_AS = {"gemma-4-26B-A4B-it-QAT-MLX-4bit": "gemma-4-26B-A4B-it-qat-4bit"}


def grade(e):
    if e.get("unbrauchbar"):
        return 6.0
    pts = len(e.get("hart", [])) + 0.5 * len(e.get("weich", []))
    for limit, g in SCALE:
        if pts <= limit:
            return g
    return 5.0


def de(x):
    return f"{x:.1f}".replace(".", ",")


def main():
    mapping = json.load(open(os.path.join(ROOT, "bewertung", "blind-zuordnung.json")))
    for lang in LANGS:
        per_model = {}
        for p in sorted(glob.glob(os.path.join(ROOT, "bewertung", "pruefung", lang, "*.json"))):
            teil = os.path.splitext(os.path.basename(p))[0]
            for tid, e in json.load(open(p)).items():
                z = mapping[lang][f"{teil}/{tid}"]
                e["_lauf"] = z["lauf"]
                per_model.setdefault(z["model"], []).append(e)
        out = {}
        for m, es in per_model.items():
            es.sort(key=lambda e: e["_lauf"])
            notes = [grade(e) for e in es]
            hart = [x for e in es for x in e.get("hart", [])]
            weich = [x for e in es for x in e.get("weich", [])]
            n = len(es)
            if all(e.get("unbrauchbar") for e in es):
                kurz = "Unbrauchbar: kein zusammenhängender Text in der Zielsprache"
            else:
                kurz = f"Je Geschichte im Schnitt {de(len(hart) / n)} harte und {de(len(weich) / n)} weiche Fehler"
                cut = sum(1 for e in es if e.get("abgeschnitten"))
                leer = sum(1 for e in es if e.get("leer"))
                if leer:
                    kurz = (f"{leer} von {n} Läufen ohne Text (Token-Limit beim Nachdenken erreicht); in den übrigen im Schnitt "
                            f"{de(len(hart) / (n - leer))} harte und {de(len(weich) / (n - leer))} weiche Fehler")
                if cut:
                    kurz += f"; {cut} von {n} Texten abgeschnitten"
            out[m] = {
                "note": round(statistics.mean(notes), 1),
                "noten_laeufe": notes,
                "kurz": kurz,
                "fehler": [f"„{x['zitat']}“ – {x['problem']}" for x in hart[:8]],
                "weiche_fehler": [f"„{x['zitat']}“ – {x['problem']}" for x in weich[:6]],
                "kommentare": [e.get("kommentar", "") for e in es],
                "anzahl": {"texte": n, "hart": len(hart), "weich": len(weich)},
            }
        for m, src in SAME_AS.items():
            if src in out:
                out[m] = dict(out[src], hinweis=f"Texte wortgleich mit {src} (gleiche Gewichte); Bewertung übernommen.")
        # Unbewertete Sonderfälle von Hand (z. B. ausgeschlossenes Basismodell)
        extra = os.path.join(ROOT, "bewertung", f"{lang}.hand.json")
        if os.path.exists(extra):
            out.update(json.load(open(extra)))
        with open(os.path.join(ROOT, "bewertung", f"{lang}.json"), "w") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(lang, {m: v["note"] for m, v in out.items()})


if __name__ == "__main__":
    main()

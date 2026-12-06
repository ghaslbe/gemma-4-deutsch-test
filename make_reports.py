#!/usr/bin/env python3
"""Erzeugt die Berichte unter ./github aus results/*.json und bewertung.json."""
import glob
import json
import os
import statistics

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "github")
RUN_DIRS = ["results", "results/run2", "results/run3"]


def load():
    """model -> Liste der Läufe (in Reihenfolge der RUN_DIRS)."""
    data = {}
    for d in RUN_DIRS:
        for p in sorted(glob.glob(os.path.join(ROOT, d, "*.json"))):
            r = json.load(open(p))
            r["_run"] = d
            data.setdefault(r["model"], []).append(r)
    return data


def med(vals):
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), 1) if vals else None


def fmt(v, suffix=""):
    """Zahl mit deutschem Dezimalkomma."""
    return "–" if v is None else f"{v}".replace(".", ",") + suffix


def think_tokens(r):
    v = r.get("reasoning_tokens")
    if v is None:
        v = ((r.get("usage") or {}).get("completion_tokens_details") or {}).get("reasoning_tokens")
    return v or 0


def main():
    os.makedirs(os.path.join(OUT, "geschichten"), exist_ok=True)
    data = load()
    bew = json.load(open(os.path.join(ROOT, "bewertung.json")))
    meta = bew.pop("_meta", {})
    info = json.load(open(os.path.join(ROOT, "models.json")))  # Server-ID -> voller Hugging-Face-Name

    rows = []
    for model, runs in data.items():
        ok = [r for r in runs if "error" not in r]
        b = bew.get(model, {})
        rows.append({
            "model": model,
            "runs": runs,
            "n": len(ok),
            "tok_s": med([r.get("tok_per_s") for r in ok]),
            "tok_s_all": [r.get("tok_per_s") for r in ok],
            "ttft": med([r.get("ttft_s") for r in ok]),
            "total": med([r.get("total_s") for r in ok]),
            "load": med([r.get("load_s") for r in ok]),
            "words": med([r.get("words") for r in ok]),
            "think": med([think_tokens(r) for r in ok]),
            "wps": med([round(r["words"] / r["total_s"], 1) for r in ok if r.get("total_s") and r.get("words")]),
            "note": b.get("note"),
            "kurz": b.get("kurz", ""),
            "fehler": b.get("fehler", []),
            "staerken": b.get("staerken", []),
            "hinweis": b.get("hinweis", ""),
        })

    by_speed = sorted(rows, key=lambda r: -(r["wps"] or 0))
    by_note = sorted(rows, key=lambda r: (r["note"] if r["note"] is not None else 9, -(r["wps"] or 0)))

    def full(m):
        return (info.get(m) or {}).get("display_name") or m

    def link(m):
        """Voller Hugging-Face-Name als Link zur Modellseite."""
        return f"[{full(m)}](https://huggingface.co/{full(m)})"

    def story(m, prefix=""):
        return f"[Text]({prefix}geschichten/{m}.md)"

    def size(m):
        return ((info.get(m) or {}).get("estimated_size_formatted") or "–").replace(".", ",")

    # ---------- geschwindigkeit.md ----------
    L = ["# Geschwindigkeit", "",
         "Sortiert nach **Wörtern pro Sekunde** (fertiger, sichtbarer Text geteilt durch die Gesamtzeit der Antwort). "
         "Das ist die Zahl, die man beim Warten spürt: Denk-Token (Reasoning) kosten Zeit, liefern aber keinen Text.",
         "",
         "| # | Modell (Hugging Face) | Größe | Wörter/s | Token/s | Gesamtzeit | Zeit bis 1. Token | Denk-Token | Wörter | Ladezeit | Läufe |",
         "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for i, r in enumerate(by_speed, 1):
        L.append(f"| {i} | {link(r['model'])} | {size(r['model'])} | {fmt(r['wps'])} | {fmt(r['tok_s'])} | {fmt(r['total'], ' s')} | "
                 f"{fmt(r['ttft'], ' s')} | {fmt(int(r['think']) if r['think'] is not None else None)} | "
                 f"{fmt(int(r['words']) if r['words'] is not None else None)} | {fmt(r['load'], ' s')} | {r['n']} |")
    L += ["", "Werte sind der Median über die Läufe. Die Ladezeit (Modell in den Speicher holen) ist getrennt gemessen "
          "und nicht in der Gesamtzeit enthalten.", "", "## Einzelläufe (Token/s)", "",
          "| Modell | " + " | ".join(f"Lauf {i+1}" for i in range(max(len(r['runs']) for r in rows))) + " |",
          "|---|" + "---:|" * max(len(r['runs']) for r in rows)]
    nmax = max(len(r["runs"]) for r in rows)
    for r in by_speed:
        cells = []
        for run in r["runs"]:
            cells.append("Fehler" if "error" in run else f"{fmt(run.get('tok_per_s'))} ({fmt(run.get('total_s'), ' s')})")
        cells += ["–"] * (nmax - len(cells))
        L.append(f"| {link(r['model'])} | " + " | ".join(cells) + " |")
    if meta.get("speed_hinweise"):
        L += ["", "## Anmerkungen", ""] + [f"- {h}" for h in meta["speed_hinweise"]]
    open(os.path.join(OUT, "geschwindigkeit.md"), "w").write("\n".join(L) + "\n")

    # ---------- deutsch-qualitaet.md ----------
    L = ["# Deutsch-Qualität", "",
         meta.get("methode", ""), "",
         "| # | Modell (Hugging Face) | Note | Kurzurteil | Geschichte |", "|---|---|:---:|---|---|"]
    for i, r in enumerate(by_note, 1):
        L.append(f"| {i} | {link(r['model'])} | {fmt(r['note'])} | {r['kurz']} | {story(r['model'])} |")
    L += ["", "Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.", ""]
    for r in by_note:
        L += [f"## {full(r['model'])} – Note {fmt(r['note'])}", "",
              f"{link(r['model'])} · {story(r['model'])}", "", r["kurz"], ""]
        if r["staerken"]:
            L += ["**Stärken**", ""] + [f"- {s}" for s in r["staerken"]] + [""]
        if r["fehler"]:
            L += ["**Gefundene Fehler**", ""] + [f"- {s}" for s in r["fehler"]] + [""]
        if r["hinweis"]:
            L += [f"*{r['hinweis']}*", ""]
    open(os.path.join(OUT, "deutsch-qualitaet.md"), "w").write("\n".join(L) + "\n")

    # ---------- geschichten/<model>.md ----------
    for r in rows:
        L = [f"# {full(r['model'])}", "",
             f"Hugging Face: {link(r['model'])} · Größe: {size(r['model'])} · Name auf dem Server: `{r['model']}`", "",
             f"Deutsch-Note: **{fmt(r['note'])}** · Wörter/s: **{fmt(r['wps'])}** · Token/s: **{fmt(r['tok_s'])}**", ""]
        for i, run in enumerate(r["runs"], 1):
            L += [f"## Lauf {i}", ""]
            if "error" in run:
                L += [f"Fehler: `{run['error']}`", ""]
                continue
            L += [f"Seed {run.get('seed', 42)} · {fmt(run.get('tok_per_s'))} Token/s · {fmt(run.get('total_s'))} s gesamt · "
                  f"{run.get('completion_tokens')} Token (davon {think_tokens(run)} Denk-Token) · "
                  f"{run.get('words')} Wörter · Ende: `{run.get('finish')}`", ""]
            text = (run.get("text") or "").strip()
            L += [("> " + text.replace("\n", "\n> ")) if text else "*(kein sichtbarer Text)*", ""]
        open(os.path.join(OUT, "geschichten", r["model"] + ".md"), "w").write("\n".join(L) + "\n")

    # ---------- README.md ----------
    L = ["# gemma-4 im Deutsch-Test: „Das Geheimnis der silbernen Taschenuhr“", ""]
    L += meta.get("fazit", []) + [""]
    L += ["## Gesamtübersicht", "",
          "| Modell (Hugging Face) | Größe | Deutsch-Note | Wörter/s | Token/s | Gesamtzeit | Kurzurteil | Geschichte |",
          "|---|---:|:---:|---:|---:|---:|---|---|"]
    for r in by_note:
        L.append(f"| {link(r['model'])} | {size(r['model'])} | {fmt(r['note'])} | {fmt(r['wps'])} | {fmt(r['tok_s'])} | "
                 f"{fmt(r['total'], ' s')} | {r['kurz']} | {story(r['model'])} |")
    L += ["", "## Berichte", "",
          "- [Deutsch-Qualität](deutsch-qualitaet.md): Noten und gefundene Fehler je Modell",
          "- [Geschwindigkeit](geschwindigkeit.md): Token/s, Wörter/s, Gesamtzeit, Einzelläufe",
          "- [Geschichten](geschichten/): alle erzeugten Texte im Wortlaut", "",
          "## Testaufbau", ""] + [f"- {s}" for s in meta.get("aufbau", [])]
    open(os.path.join(OUT, "README.md"), "w").write("\n".join(L) + "\n")
    print("Berichte geschrieben nach", OUT)


if __name__ == "__main__":
    main()

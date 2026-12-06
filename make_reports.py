#!/usr/bin/env python3
"""Erzeugt die Berichte unter ./github aus results/<sprache>/run<n>/*.json und bewertung/*.json."""
import glob
import json
import os
import shutil
import statistics

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "github")
LANGS = {"de": "Deutsch", "en": "Englisch", "it": "Italienisch", "fr": "Französisch", "es": "Spanisch"}
FILES = {"de": "deutsch", "en": "englisch", "it": "italienisch", "fr": "franzoesisch", "es": "spanisch"}


def jload(path, default=None):
    return json.load(open(path)) if os.path.exists(path) else default


def med(vals, nd=1):
    vals = [v for v in vals if v is not None]
    return round(statistics.median(vals), nd) if vals else None


def mean(vals, nd=1):
    vals = [v for v in vals if v is not None]
    return round(statistics.mean(vals), nd) if vals else None


def fmt(v, suffix=""):
    """Zahl mit deutschem Dezimalkomma."""
    return "–" if v is None else f"{v}".replace(".", ",") + suffix


def f2(v):
    """Zahl mit zwei Nachkommastellen."""
    return "–" if v is None else f"{v:.2f}".replace(".", ",")


def think_tokens(r):
    v = r.get("reasoning_tokens")
    if v is None:
        v = ((r.get("usage") or {}).get("completion_tokens_details") or {}).get("reasoning_tokens")
    return v or 0


def load_runs():
    """model -> lang -> Liste der Läufe (sortiert nach Laufnummer)."""
    data = {}
    for lang in LANGS:
        for p in sorted(glob.glob(os.path.join(ROOT, "results", lang, "run*", "*.json"))):
            r = json.load(open(p))
            r["_n"] = int(os.path.basename(os.path.dirname(p))[3:])
            data.setdefault(r["model"], {}).setdefault(lang, []).append(r)
    for m in data:
        for lang in data[m]:
            data[m][lang].sort(key=lambda r: r["_n"])
    return data


def main():
    data = load_runs()
    info = jload(os.path.join(ROOT, "models.json"), {})
    meta = jload(os.path.join(ROOT, "bewertung", "meta.json"), {})
    bew = {lang: jload(os.path.join(ROOT, "bewertung", f"{lang}.json"), {}) for lang in LANGS}
    failed = [jload(p) for p in sorted(glob.glob(os.path.join(ROOT, "results", "fehler", "*.json")))]
    failed = [f for f in failed if f["model"] not in data]

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for lang in LANGS:
        os.makedirs(os.path.join(OUT, "geschichten", lang), exist_ok=True)

    def full(m):
        return (info.get(m) or {}).get("display_name") or m

    def link(m):
        """Voller Name als Link zur Hugging-Face-Seite (ohne Link, wenn keine Seite bekannt ist)."""
        repo = (info.get(m) or {}).get("hf_repo")
        if repo == "":
            return full(m)
        return f"[{full(m)}](https://huggingface.co/{repo or full(m)})"

    def server(m):
        return (info.get(m) or {}).get("server") or "–"

    def size(m):
        return ((info.get(m) or {}).get("estimated_size_formatted") or "–").replace(".", ",")

    def ok_runs(m, lang=None):
        """Fehlerfreie Läufe; als gebremst markierte zählen nicht in die Geschwindigkeit."""
        langs = [lang] if lang else list(LANGS)
        return [r for l in langs for r in data[m].get(l, []) if "error" not in r and not r.get("throttled")]

    def wps(r):
        return r["words"] / r["total_s"] if r.get("total_s") else None

    def note(m, lang):
        return (bew[lang].get(m) or {}).get("note")

    rows = []
    for m in data:
        runs = ok_runs(m)
        notes = {l: note(m, l) for l in LANGS}
        have = [v for v in notes.values() if v is not None]
        rows.append({
            "model": m, "n": len(runs),
            "tok_s": med([r.get("tok_per_s") for r in runs]),
            "wps": med([wps(r) for r in runs]),
            "total": med([r.get("total_s") for r in runs]),
            "ttft": med([r.get("ttft_s") for r in runs], 2),
            "think": med([think_tokens(r) for r in runs], 0),
            # Ladezeiten unter 2 s heißen nur: Das Modell lag schon im Speicher
            "load": med([r.get("load_s") for r in runs if (r.get("load_s") or 0) >= 2]),
            "notes": notes,
            "avg": mean(have, 2) if len(have) == len(LANGS) else None,
            "excluded": (meta.get("ausgeschlossen") or {}).get(m),
        })
    active = [r for r in rows if not r["excluded"]]
    by_speed = sorted(active, key=lambda r: -(r["wps"] or 0))
    by_avg = sorted(active, key=lambda r: (r["avg"] if r["avg"] is not None else 9, -(r["wps"] or 0)))

    def write(name, lines):
        with open(os.path.join(OUT, name), "w") as f:
            f.write("\n".join(lines) + "\n")

    # ---------- README.md ----------
    L = ["# Lokale Modelle im Sprachtest: „Das Geheimnis der silbernen Taschenuhr“", ""]
    L += meta.get("fazit", []) + ["", "## Gesamtübersicht", "",
          "Noten von 1 (sehr gut) bis 6 (ungenügend), nur für die Sprache. Geschwindigkeit als Median über alle Läufe.", "",
          "| Modell (Hugging Face) | Server | Größe | " + " | ".join(LANGS.values()) + " | Ø Note | Wörter/s | Token/s | Zeit je Geschichte |",
          "|---|---|---:|" + ":---:|" * len(LANGS) + ":---:|---:|---:|---:|"]
    for r in by_avg:
        L.append(f"| {link(r['model'])} | {server(r['model'])} | {size(r['model'])} | " + " | ".join(fmt(r["notes"][l]) for l in LANGS) +
                 f" | **{f2(r['avg'])}** | {fmt(r['wps'])} | {fmt(r['tok_s'])} | {fmt(r['total'], ' s')} |")
    excl = [r for r in rows if r["excluded"]]
    if excl or failed:
        L += ["", "## Nicht gewertet", ""]
        L += [f"- {link(r['model'])} ({size(r['model'])}): {r['excluded']}" for r in excl]
        why = meta.get("nicht_startbar") or "ließ sich auf dem Server nicht starten"
        L += [f"- {link(f['model'])} ({size(f['model'])}): {why}" for f in failed]
    ohne = {m: t for m, t in (meta.get("ohne_daten") or {}).items() if m not in data}
    if ohne:
        if not (excl or failed):
            L += ["", "## Nicht gewertet", ""]
        L += [f"- {link(m)} ({size(m)}): {t}" for m, t in ohne.items()]
    L += ["", "## Berichte", ""]
    L += [f"- [{LANGS[l]}]({FILES[l]}.md): Noten und gefundene Fehler je Modell" for l in LANGS]
    L += ["- [Geschwindigkeit](geschwindigkeit.md): Token/s, Wörter/s, Zeit je Geschichte, Denk-Token",
          "- [Geschichten](geschichten/): alle erzeugten Texte im Wortlaut, nach Sprache", "",
          "## Testaufbau", ""] + [f"- {s}" for s in meta.get("aufbau", [])]
    write("README.md", L)

    # ---------- geschwindigkeit.md ----------
    L = ["# Geschwindigkeit", "",
         "Sortiert nach **Wörtern pro Sekunde**: sichtbarer Text geteilt durch die gesamte Antwortzeit. "
         "Das ist die Zahl, die man beim Warten spürt, denn Denk-Token (Reasoning) kosten Zeit, liefern aber keinen Text. "
         "Alle Werte sind Mediane über alle Läufe und Sprachen.", "",
         "| # | Modell (Hugging Face) | Server | Größe | Wörter/s | Token/s | Zeit je Geschichte | Zeit bis 1. Token | Denk-Token | Ladezeit | Läufe |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for i, r in enumerate(by_speed, 1):
        L.append(f"| {i} | {link(r['model'])} | {server(r['model'])} | {size(r['model'])} | {fmt(r['wps'])} | {fmt(r['tok_s'])} | {fmt(r['total'], ' s')} | "
                 f"{fmt(r['ttft'], ' s')} | {fmt(int(r['think']) if r['think'] is not None else None)} | {fmt(r['load'], ' s')} | {r['n']} |")
    L += ["", "Die Ladezeit (Modell in den Speicher holen) ist getrennt gemessen und nicht in der Zeit je Geschichte enthalten. "
          "Ein Strich bedeutet: Das Modell lag bei der Messung schon im Speicher.", "",
          "## Token pro Sekunde je Sprache", "",
          "| Modell | " + " | ".join(LANGS.values()) + " | Spanne aller Läufe |", "|---|" + "---:|" * (len(LANGS) + 1)]
    for r in by_speed:
        m = r["model"]
        allv = [x.get("tok_per_s") for x in ok_runs(m) if x.get("tok_per_s")]
        span = f"{fmt(min(allv))} – {fmt(max(allv))}" if allv else "–"
        L.append(f"| {link(m)} | " + " | ".join(fmt(med([x.get('tok_per_s') for x in ok_runs(m, l)])) for l in LANGS) + f" | {span} |")
    L += ["", "## Wörter pro Sekunde je Sprache", "",
          "| Modell | " + " | ".join(LANGS.values()) + " |", "|---|" + "---:|" * len(LANGS)]
    for r in by_speed:
        m = r["model"]
        L.append(f"| {link(m)} | " + " | ".join(fmt(med([wps(x) for x in ok_runs(m, l)])) for l in LANGS) + " |")
    if meta.get("speed_hinweise"):
        L += ["", "## Anmerkungen", ""] + [f"- {h}" for h in meta["speed_hinweise"]]
    write("geschwindigkeit.md", L)

    # ---------- <sprache>.md ----------
    for lang, name in LANGS.items():
        b = bew[lang]
        ranked = sorted([r for r in rows if lang in data[r["model"]]],
                        key=lambda r: (note(r["model"], lang) if note(r["model"], lang) is not None else 9, -(r["wps"] or 0)))
        L = [f"# {name}", "", (meta.get("methode") or ""), "",
             "| # | Modell (Hugging Face) | Note | Kurzurteil | Wörter/s | Geschichten |", "|---|---|:---:|---|---:|---|"]
        for i, r in enumerate(ranked, 1):
            m = r["model"]
            e = b.get(m) or {}
            w = med([wps(x) for x in ok_runs(m, lang)])
            L.append(f"| {i} | {link(m)} | {fmt(e.get('note'))} | {e.get('kurz', '')} | {fmt(w)} | [Texte](geschichten/{lang}/{m}.md) |")
        L += ["", "Note = Schulnote von 1 (sehr gut) bis 6 (ungenügend), bezogen nur auf die Sprache, nicht auf die Handlung.", ""]
        for r in ranked:
            m = r["model"]
            e = b.get(m)
            if not e:
                continue
            L += [f"## {full(m)} – Note {fmt(e.get('note'))}", "", f"{link(m)} · [Texte](geschichten/{lang}/{m}.md)", "", e.get("kurz", ""), ""]
            if e.get("noten_laeufe"):
                L += ["Einzelnoten der Läufe: " + " / ".join(fmt(x) for x in e["noten_laeufe"]), ""]
            if e.get("staerken"):
                L += ["**Stärken**", ""] + [f"- {s}" for s in e["staerken"]] + [""]
            if e.get("fehler"):
                L += ["**Harte Fehler (Auswahl)**", ""] + [f"- {s}" for s in e["fehler"]] + [""]
            if e.get("weiche_fehler"):
                L += ["**Weiche Fehler (Auswahl)**", ""] + [f"- {s}" for s in e["weiche_fehler"]] + [""]
            if e.get("hinweis"):
                L += [f"*{e['hinweis']}*", ""]
        write(f"{FILES[lang]}.md", L)

    # ---------- geschichten/<sprache>/<modell>.md ----------
    for m in data:
        for lang, runs in data[m].items():
            L = [f"# {full(m)} – {LANGS[lang]}", "",
                 f"Hugging Face: {link(m)} · Größe: {size(m)} · Name auf dem Server: `{m}`", "",
                 f"Note {LANGS[lang]}: **{fmt(note(m, lang))}**", ""]
            for r in runs:
                L += [f"## Lauf {r['_n']}", ""]
                if "error" in r:
                    L += [f"Fehler: `{r['error']}`", ""]
                    continue
                L += [f"Seed {r.get('seed', 41 + r['_n'])} · {fmt(r.get('tok_per_s'))} Token/s · {fmt(r.get('total_s'))} s gesamt · "
                      f"{r.get('completion_tokens')} Token (davon {think_tokens(r)} Denk-Token) · {r.get('words')} Wörter · Ende: `{r.get('finish')}`", ""]
                text = (r.get("text") or "").strip()
                if len(text) > 6000:
                    text = text[:6000] + " […gekürzt]"
                L += [("> " + text.replace("\n", "\n> ")) if text else "*(kein sichtbarer Text)*", ""]
            write(os.path.join("geschichten", lang, m + ".md"), L)

    print(f"Berichte geschrieben nach {OUT}: {len(data)} Modelle, {sum(r['n'] for r in rows)} Läufe")


if __name__ == "__main__":
    main()

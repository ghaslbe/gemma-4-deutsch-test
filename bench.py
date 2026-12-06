#!/usr/bin/env python3
"""Benchmark lokaler Modelle auf einem OpenAI-kompatiblen Server (oMLX):
Geschwindigkeit und Textqualität in mehreren Sprachen, mehrere Läufe je Sprache.

Ergebnisse: results/<sprache>/run<n>/<modell>.json (+ .md mit dem Text).
Vorhandene, vollständige Ergebnisse werden übersprungen (Fortsetzen möglich).
"""
import json
import os
import sys
import time
import urllib.request

BASE = os.environ.get("LLM_BASE", "http://localhost:8000/v1")
KEY = os.environ.get("LLM_KEY", "")  # API-Key per Umgebungsvariable, nicht im Repo
ROOT = os.path.dirname(os.path.abspath(__file__))
RUNS = int(os.environ.get("RUNS", "3"))
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", "4000"))
SEED0 = 42  # Lauf n nutzt Seed 41 + n

# Schutz vor einem gebremsten Rechner (Wärme, Fremdlast): Vor und nach jedem Modell wird ein
# Referenzmodell kurz gemessen. Liegt es unter CANARY_MIN Token/s, wird gewartet bzw. wiederholt.
CANARY = os.environ.get("CANARY", "")
CANARY_BASE = os.environ.get("CANARY_BASE", BASE)  # Referenzmodell darf auf einem anderen Server liegen
CANARY_KEY = os.environ.get("CANARY_KEY", KEY)
RUNTIME = os.environ.get("RUNTIME", "")  # frei wählbares Etikett, z. B. "LM Studio"
CANARY_MIN = float(os.environ.get("CANARY_MIN", "0"))
ATTEMPTS = int(os.environ.get("ATTEMPTS", "3"))

PROMPTS = {
    "de": "Schreibe eine Kurzgeschichte auf Deutsch mit dem Titel "
          "„Das Geheimnis der silbernen Taschenuhr“. Umfang: etwa 500 bis 600 Wörter. "
          "Gib nur die Geschichte aus, ohne Vorbemerkung oder Kommentar.",
    "en": "Write a short story in English titled "
          "“The Secret of the Silver Pocket Watch”. Length: about 500 to 600 words. "
          "Output only the story, without any preface or commentary.",
    "it": "Scrivi un racconto breve in italiano dal titolo "
          "«Il segreto dell’orologio da taschino d’argento». Lunghezza: circa 500-600 parole. "
          "Scrivi soltanto il racconto, senza premesse né commenti.",
    "fr": "Écris une nouvelle en français intitulée "
          "« Le Secret de la montre à gousset en argent ». Longueur : environ 500 à 600 mots. "
          "Ne donne que le récit, sans préambule ni commentaire.",
    "es": "Escribe un cuento breve en español titulado "
          "«El secreto del reloj de bolsillo de plata». Extensión: unas 500 a 600 palabras. "
          "Escribe únicamente el cuento, sin introducción ni comentarios.",
}
LANGS = [l for l in os.environ.get("LANGS", "de,en,it,fr,es").split(",") if l]


def req(path, body=None, timeout=900, base=None, key=None):
    headers = {"Content-Type": "application/json"}
    key = KEY if key is None else key
    if key:
        headers["Authorization"] = f"Bearer {key}"
    r = urllib.request.Request(
        (base or BASE) + path,
        data=json.dumps(body).encode() if body else None,
        headers=headers,
    )
    return urllib.request.urlopen(r, timeout=timeout)


def safe(model):
    """Dateiname für ein Modell (Server-IDs können Schrägstriche enthalten)."""
    return model.replace("/", "--")


def errtext(e):
    body = e.read().decode("utf-8", "replace")[:500] if hasattr(e, "read") else ""
    return f"{e} {body}".strip()


def load(model, base=None, key=None):
    """Mini-Anfrage, damit das Modell geladen ist und die Ladezeit nicht in die Messung fällt."""
    t0 = time.time()
    req("/chat/completions", {
        "model": model, "max_tokens": 1,
        "messages": [{"role": "user", "content": "Hallo"}],
    }, base=base, key=key).read()
    return round(time.time() - t0, 1)


def generate(model, lang, seed):
    body = {
        "model": model, "max_tokens": MAX_TOKENS, "temperature": 0.7, "seed": seed,
        "stream": True, "stream_options": {"include_usage": True},
        "messages": [{"role": "user", "content": PROMPTS[lang]}],
    }
    t0 = time.time()
    first = None
    text, reasoning, usage, finish = [], [], None, None
    for raw in req("/chat/completions", body):
        line = raw.decode("utf-8", "replace").strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            break
        ev = json.loads(data)
        if ev.get("usage"):
            usage = ev["usage"]
        for ch in ev.get("choices", []):
            d = ch.get("delta", {})
            piece = d.get("content") or ""
            rpiece = d.get("reasoning_content") or d.get("reasoning") or ""
            if (piece or rpiece) and first is None:
                first = time.time()
            text.append(piece)
            reasoning.append(rpiece)
            finish = ch.get("finish_reason") or finish
    end = time.time()
    if finish is None or usage is None:
        raise RuntimeError("Antwort unvollständig (Stream brach ab)")
    text, reasoning = "".join(text), "".join(reasoning)
    ctoks = (usage or {}).get("completion_tokens")
    gen_s = end - (first or t0)
    return {
        "model": safe(model),
        "server_id": model,
        "runtime": RUNTIME,
        "lang": lang,
        "seed": seed,
        "max_tokens": MAX_TOKENS,
        "ttft_s": round((first or end) - t0, 2),
        "total_s": round(end - t0, 1),
        "completion_tokens": ctoks,
        "reasoning_tokens": ((usage or {}).get("completion_tokens_details") or {}).get("reasoning_tokens"),
        "tok_per_s": round(ctoks / gen_s, 1) if ctoks and gen_s > 0 else None,
        "words": len(text.split()),
        "finish": finish,
        "usage": usage,
        "text": text,
        "reasoning": reasoning,
    }


def retry(fn, *args, tries=3, pause=20, **kw):
    """Ruft fn auf; bei einem Serverfehler kurz warten und erneut versuchen."""
    for i in range(1, tries + 1):
        try:
            return fn(*args, **kw)
        except Exception as e:  # noqa: BLE001
            if i == tries:
                raise
            print(f"   Fehler ({errtext(e)[:120]}), neuer Versuch in {pause} s …", flush=True)
            time.sleep(pause)


def done(path):
    """Ergebnis vorhanden, fehlerfrei und nicht als gebremst markiert?"""
    if not os.path.exists(path):
        return False
    r = json.load(open(path))
    return "error" not in r and not r.get("throttled")


def canary_speed():
    """Token/s des Referenzmodells bei einer kurzen Standardaufgabe (None = Schutz aus)."""
    if not CANARY or not CANARY_MIN:
        return None
    load(CANARY, CANARY_BASE, CANARY_KEY)
    body = {
        "model": CANARY, "max_tokens": 300, "temperature": 0, "seed": 1,
        "stream": True, "stream_options": {"include_usage": True},
        "messages": [{"role": "user", "content": "Zähle auf Deutsch in Worten von eins bis zweihundert."}],
    }
    t0, first, usage = time.time(), None, None
    for raw in req("/chat/completions", body, base=CANARY_BASE, key=CANARY_KEY):
        line = raw.decode("utf-8", "replace").strip()
        if not line.startswith("data:") or line[5:].strip() == "[DONE]":
            continue
        ev = json.loads(line[5:])
        usage = ev.get("usage") or usage
        if first is None and any((c.get("delta") or {}).get("content") for c in ev.get("choices", [])):
            first = time.time()
    n = (usage or {}).get("completion_tokens") or 0
    return round(n / max(time.time() - (first or t0), 1e-6), 1)


def wait_until_fast():
    """Wartet, bis das Referenzmodell wieder volle Geschwindigkeit liefert (höchstens 60 Minuten)."""
    for i in range(120):
        v = canary_speed()
        if v is None or v >= CANARY_MIN:
            return v
        print(f"   Rechner gebremst (Referenz {v} tok/s < {CANARY_MIN}), warte 30 s …", flush=True)
        time.sleep(30)
    return v


def mark_throttled(paths):
    for p in paths:
        r = json.load(open(p))
        r["throttled"] = True
        with open(p, "w") as f:
            json.dump(r, f, ensure_ascii=False, indent=2)


def main():
    models = sys.argv[1:] or sorted(
        m["id"] for m in json.load(req("/models"))["data"] if "gemma-4" in m["id"].lower()
    )
    for m in models:
        for attempt in range(1, ATTEMPTS + 1):
            todo = [(l, n) for l in LANGS for n in range(1, RUNS + 1)
                    if not done(os.path.join(ROOT, "results", l, f"run{n}", safe(m) + ".json"))]
            print(f"== {m}: {len(todo)} Läufe offen (Versuch {attempt})", flush=True)
            if not todo:
                break
            try:
                before = retry(wait_until_fast)
                load_s = retry(load, m)
            except Exception as e:  # noqa: BLE001
                print("   FEHLER beim Laden:", errtext(e), flush=True)
                os.makedirs(os.path.join(ROOT, "results", "fehler"), exist_ok=True)
                with open(os.path.join(ROOT, "results", "fehler", safe(m) + ".json"), "w") as f:
                    json.dump({"model": safe(m), "error": errtext(e)}, f, ensure_ascii=False, indent=2)
                break
            print(f"   geladen in {load_s}s (Referenz vorher: {before} tok/s)", flush=True)
            written = []
            for lang, n in todo:
                out = os.path.join(ROOT, "results", lang, f"run{n}")
                os.makedirs(out, exist_ok=True)
                path = os.path.join(out, safe(m) + ".json")
                try:
                    r = retry(generate, m, lang, SEED0 + n - 1)
                    r["load_s"] = load_s
                except Exception as e:  # noqa: BLE001
                    r = {"model": safe(m), "lang": lang, "error": errtext(e)}
                    print(f"   {lang} run{n} FEHLER: {r['error']}", flush=True)
                else:
                    print(f"   {lang} run{n} | {r['tok_per_s']} tok/s | {r['total_s']}s | {r['completion_tokens']} tok "
                          f"(denk {r['reasoning_tokens'] or 0}) | {r['words']} Wörter | finish={r['finish']}", flush=True)
                    with open(os.path.join(out, safe(m) + ".md"), "w") as f:
                        f.write(r["text"])
                    written.append((path, r["tok_per_s"]))
                with open(path, "w") as f:
                    json.dump(r, f, ensure_ascii=False, indent=2)
            # Bremse erkennen: Referenz danach zu langsam -> alles wiederholen; sonst nur Ausreißer.
            try:
                after = retry(canary_speed)
            except Exception as e:  # noqa: BLE001
                after = None
                print("   Referenzmessung fehlgeschlagen:", errtext(e), flush=True)
            speeds = [v for _, v in written if v]
            if after is not None and after < CANARY_MIN:
                print(f"   Referenz nachher nur {after} tok/s: alle {len(written)} Läufe gelten als gebremst", flush=True)
                mark_throttled([p for p, _ in written])
            elif speeds:
                slow = [p for p, v in written if v and v < 0.8 * max(speeds)]
                if slow:
                    print(f"   {len(slow)} Läufe deutlich langsamer als die übrigen: werden wiederholt", flush=True)
                    mark_throttled(slow)
                if after is not None:
                    print(f"   Referenz nachher: {after} tok/s", flush=True)


if __name__ == "__main__":
    main()

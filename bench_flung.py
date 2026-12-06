#!/usr/bin/env python3
"""Misst FLUNG 8B (Black Forest Labs) mit demselben Auftrag wie bench.py.

FLUNG ist kein gewöhnliches Sprachmodell: Es entwirft 128 Token auf einmal und
verfeinert sie schrittweise. oMLX und LM Studio führen es nicht aus, deshalb
läuft es hier direkt über das Skript flung_mlx.py, das der MLX-Umsetzung
beiliegt (z. B. Xylolabs/flung-8b-MLX-8bit).

    pip install mlx transformers numpy jinja2 huggingface_hub
    hf download Xylolabs/flung-8b-MLX-8bit --local-dir flung-8b-MLX-8bit
    python3 bench_flung.py flung-8b-MLX-8bit

Ergebnisse landen wie bei bench.py unter results/<sprache>/run<n>/.
"""
import json
import os
import sys
import time
from pathlib import Path

from bench import PROMPTS

RUNS = int(os.environ.get("RUNS", "3"))
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", "4000"))
LANGS = os.environ.get("LANGS", "de,en,it,fr,es").split(",")
RUNTIME = os.environ.get("RUNTIME", "MLX-Skript")
OUT = Path(__file__).parent / "results"


def main():
    model_dir = Path(sys.argv[1]).resolve()
    name = model_dir.name
    sys.path.insert(0, str(model_dir))
    import flung_mlx  # liegt im Modellordner
    from transformers import AutoTokenizer

    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(str(model_dir))
    model = flung_mlx.load_flung_mlx(model_dir)
    load_s = round(time.time() - t0, 1)
    print(f"== {name}: geladen in {load_s}s", flush=True)

    for lang in LANGS:
        for n in range(1, RUNS + 1):
            path = OUT / lang / f"run{n}" / f"{name}.json"
            if path.exists():
                continue
            seed = 41 + n
            t0 = time.time()
            # Voreinstellungen des Modells: 64 Schritte je Block, Abbruch nach
            # 4 unveränderten Schritten, Temperatur 0.3, top-p 0.9
            out = model.generate_chat(
                [{"role": "user", "content": PROMPTS[lang]}], tok,
                max_new_tokens=MAX_TOKENS, seed=seed,
            )
            total = time.time() - t0
            text = out["text"]
            finished = len(out["reply_ids"]) < len(out["ids"])
            res = {
                "model": name,
                "server_id": name,
                "runtime": RUNTIME,
                "lang": lang,
                "seed": seed,
                "max_tokens": MAX_TOKENS,
                "ttft_s": round(total, 2),  # kein Streaming: Text erscheint erst am Ende
                "total_s": round(total, 1),
                "completion_tokens": out["n_tokens"],
                "reasoning_tokens": 0,
                "tok_per_s": round(out["n_tokens"] / total, 1) if total > 0 else None,
                "words": len(text.split()),
                "finish": "stop" if finished else "length",
                "usage": {"completion_tokens": out["n_tokens"]},
                "nfe_per_block": round(out["nfe_per_block"], 1),
                "text": text,
                "reasoning": "",
                "load_s": load_s,
            }
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            path.with_suffix(".md").write_text(text + "\n", encoding="utf-8")
            print(f"   {lang} run{n} | {res['tok_per_s']} tok/s | {res['total_s']}s | "
                  f"{res['completion_tokens']} tok | {res['words']} Wörter | finish={res['finish']}", flush=True)


if __name__ == "__main__":
    main()

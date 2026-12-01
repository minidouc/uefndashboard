#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teste/runner.py — Intermédiaire de benchmark API (mesure temps, tokens, coût $)
et enregistreur optionnel pour les runs manuels dans les IDE.

Zéro dépendance externe (Python 3 stdlib uniquement).
Supporte : OpenRouter, OpenAI, Qwen/DashScope, Groq, Ollama local (OpenAI-compatible)
et Anthropic Messages API. Supporte aussi la Vision (etape_06_critique_visuel).

Exemples :
  # Lancer un test via OpenRouter sur plusieurs modèles d'un coup :
  export OPENROUTER_API_KEY="sk-or-..."
  python teste/runner.py run etape_03_code_verse --version v1 --provider openrouter \
      --models qwen/qwen3-coder,anthropic/claude-sonnet-4,openai/gpt-4.1-mini

  # Lancer un test sur Ollama en local :
  python teste/runner.py run etape_02a_plan_2d --version v1 --provider ollama \
      --models qwen2.5-coder:14b

  # Enregistrer les métriques d'un test fait à la main dans un IDE (optionnel) :
  python teste/runner.py meta teste/etape_03_code_verse/resultats/v1__claudecode__sonnet.verse \
      --seconds 24 --tokens-in 1800 --tokens-out 620 --attempts 1 --cost 0.015
"""
import argparse
import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))

PROVIDERS = {
    "openrouter": {
        "kind": "openai",
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "env": "OPENROUTER_API_KEY",
    },
    "openai": {
        "kind": "openai",
        "url": "https://api.openai.com/v1/chat/completions",
        "env": "OPENAI_API_KEY",
    },
    "qwen": {
        "kind": "openai",
        "url": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions",
        "env": "DASHSCOPE_API_KEY",
    },
    "groq": {
        "kind": "openai",
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "env": "GROQ_API_KEY",
    },
    "ollama": {
        "kind": "openai",
        "url": "http://127.0.0.1:11434/v1/chat/completions",
        "env": "",
    },
    "anthropic": {
        "kind": "anthropic",
        "url": "https://api.anthropic.com/v1/messages",
        "env": "ANTHROPIC_API_KEY",
    },
}


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def safe_slug(s):
    return re.sub(r"[^a-zA-Z0-9._-]+", "-", s).strip("-")


def build_step_payload(step_dir):
    prompt_path = os.path.join(step_dir, "PROMPT.md")
    with open(prompt_path, "r", encoding="utf-8") as f:
        prompt_text = f.read()

    res_dir = os.path.join(step_dir, "ressources")
    text_blocks = [prompt_text, "\n---\n# RESSOURCES FOURNIES\n"]
    images = []

    if os.path.isdir(res_dir):
        for name in sorted(os.listdir(res_dir)):
            full = os.path.join(res_dir, name)
            if not os.path.isfile(full):
                continue
            ext = os.path.splitext(name)[1].lower()
            if ext in (".png", ".jpg", ".jpeg", ".webp"):
                with open(full, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("ascii")
                mime = "image/png" if ext == ".png" else "image/jpeg"
                images.append((name, mime, b64))
                text_blocks.append(f"\n[IMAGE JOINTE : ressources/{name}]\n")
            else:
                with open(full, "r", encoding="utf-8") as f:
                    content = f.read()
                text_blocks.append(f"\n## Fichier : ressources/{name}\n```\n{content}\n```\n")

    return "\n".join(text_blocks), images


def call_openai_compatible(url, api_key, model, user_text, images, temperature, timeout):
    if images:
        content = [{"type": "text", "text": user_text}]
        for name, mime, b64 in images:
            content.append({"type": "text", "text": f"Image: {name}"})
            content.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}})
    else:
        content = user_text

    body = {
        "model": model,
        "temperature": temperature,
        "messages": [
            {"role": "system", "content": "Suis strictement le format de sortie demandé sans texte superflu."},
            {"role": "user", "content": content},
        ],
    }
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), headers=headers, method="POST")
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    elapsed = round(time.time() - t0, 2)

    text = data["choices"][0]["message"]["content"]
    usage = data.get("usage") or {}
    return {
        "text": text,
        "duration_s": elapsed,
        "tokens_in": usage.get("prompt_tokens"),
        "tokens_out": usage.get("completion_tokens"),
        "cost_usd": usage.get("cost"),
    }


def call_anthropic(url, api_key, model, user_text, images, temperature, timeout):
    content = []
    for name, mime, b64 in images:
        content.append({"type": "text", "text": f"Image: {name}"})
        content.append({"type": "image", "source": {"type": "base64", "media_type": mime, "data": b64}})
    content.append({"type": "text", "text": user_text})

    body = {
        "model": model,
        "max_tokens": 4096,
        "temperature": temperature,
        "system": "Suis strictement le format de sortie demandé sans texte superflu.",
        "messages": [{"role": "user", "content": content}],
    }
    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), headers=headers, method="POST")
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    elapsed = round(time.time() - t0, 2)

    parts = [b.get("text", "") for b in (data.get("content") or []) if b.get("type") == "text"]
    usage = data.get("usage") or {}
    return {
        "text": "\n".join(parts),
        "duration_s": elapsed,
        "tokens_in": usage.get("input_tokens"),
        "tokens_out": usage.get("output_tokens"),
        "cost_usd": None,
    }


def cmd_run(args):
    step_dir = os.path.join(ROOT, args.step)
    if not os.path.isdir(step_dir):
        print(f"ERREUR: étape introuvable : {step_dir}", file=sys.stderr)
        return 1

    prov = PROVIDERS[args.provider]
    url = args.endpoint or prov["url"]
    api_key = os.environ.get(prov["env"], "") if prov["env"] else ""
    if prov["env"] and not api_key:
        print(f"ERREUR: variable d'environnement {prov['env']} manquante.", file=sys.stderr)
        return 1

    ext = ".verse" if args.step == "etape_03_code_verse" else ".json"
    user_text, images = build_step_payload(step_dir)
    res_dir = os.path.join(step_dir, "resultats")
    os.makedirs(res_dir, exist_ok=True)

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    for model in models:
        print(f"[RUN] {args.step} | {args.version} | {args.provider} / {model} ...")
        try:
            if prov["kind"] == "anthropic":
                out = call_anthropic(url, api_key, model, user_text, images, args.temperature, args.timeout)
            else:
                out = call_openai_compatible(url, api_key, model, user_text, images, args.temperature, args.timeout)
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")[:400]
            print(f"  ERREUR HTTP {e.code}: {err_body}", file=sys.stderr)
            continue
        except Exception as e:
            print(f"  ERREUR: {e}", file=sys.stderr)
            continue

        base = f"{safe_slug(args.version)}__{safe_slug(args.provider)}__{safe_slug(model)}"
        out_path = os.path.join(res_dir, base + ext)
        meta_path = os.path.join(res_dir, base + ".meta.json")

        with open(out_path, "w", encoding="utf-8") as f:
            f.write(out["text"].strip() + "\n")

        meta = {
            "ts_utc": now_utc(),
            "prompt_version": args.version,
            "ide_or_provider": args.provider,
            "model": model,
            "duration_s": out["duration_s"],
            "tokens_in": out["tokens_in"],
            "tokens_out": out["tokens_out"],
            "cost_usd": out["cost_usd"],
            "attempts": 1,
            "temperature": args.temperature,
        }
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

        print(
            f"  OK ({out['duration_s']}s | in={out['tokens_in']} out={out['tokens_out']} | cost={out['cost_usd']}) -> {os.path.relpath(out_path, ROOT)}"
        )

    return 0


def cmd_meta(args):
    target = os.path.abspath(args.result_file)
    if not os.path.isfile(target):
        print(f"ERREUR: fichier résultat introuvable : {target}", file=sys.stderr)
        return 1
    meta_path = os.path.splitext(target)[0] + ".meta.json"
    meta = {
        "ts_utc": now_utc(),
        "duration_s": args.seconds,
        "tokens_in": args.tokens_in,
        "tokens_out": args.tokens_out,
        "cost_usd": args.cost,
        "attempts": args.attempts,
        "notes": args.notes,
    }
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"OK métriques enregistrées -> {meta_path}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Runner API & enregistreur métriques pour teste/")
    sp = ap.add_subparsers(dest="cmd", required=True)

    r = sp.add_parser("run", help="Lancer une étape sur un ou plusieurs modèles API")
    r.add_argument("step", help="Nom du dossier d'étape (ex: etape_03_code_verse)")
    r.add_argument("--version", default="v1", help="Version du prompt (v1, v2, v3...)")
    r.add_argument("--provider", default="openrouter", choices=sorted(PROVIDERS.keys()))
    r.add_argument("--endpoint", default=None, help="Endpoint custom OpenAI-compatible")
    r.add_argument("--models", required=True, help="Modèles séparés par des virgules")
    r.add_argument("--temperature", type=float, default=0.2)
    r.add_argument("--timeout", type=int, default=120)

    m = sp.add_parser("meta", help="Attacher temps/tokens/coût à un fichier résultat fait dans un IDE")
    m.add_argument("result_file", help="Chemin du fichier résultat (.json ou .verse)")
    m.add_argument("--seconds", type=float, default=None)
    m.add_argument("--tokens-in", type=int, default=None)
    m.add_argument("--tokens-out", type=int, default=None)
    m.add_argument("--cost", type=float, default=None)
    m.add_argument("--attempts", type=int, default=1)
    m.add_argument("--notes", default="")

    args = ap.parse_args()
    if args.cmd == "run":
        return cmd_run(args)
    return cmd_meta(args)


if __name__ == "__main__":
    sys.exit(main())

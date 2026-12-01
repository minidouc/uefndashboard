#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teste/dashboard.py — Prompt Lab UEFN (Dashboard local zéro dépendance).

Lance un serveur léger Python stdlib sur http://127.0.0.1:4320 pour :
  1. Copier en 1 clic le Prompt + toutes ses Ressources vers n'importe quel IDE
     (Claude Code, Antigravity, Codex, Qwen/Qoder, Cursor...).
  2. Chronométrer et coller le résultat d'un IDE (ou lancer en direct via API)
     pour obtenir le score /100 et les défauts instantanément.
  3. Diagnostiquer les erreurs récurrentes (>= 2 modèles = défaut du prompt),
     éditer PROMPT.md sur place et versionner v1 -> v2 -> v3.
  4. Voter en Arène Aveugle A/B (avec rendu SVG des plans 2D) entre les ADMIS.

Usage :
  python teste/dashboard.py
  python teste/dashboard.py --port 4320
"""
import argparse
import html
import json
import mimetypes
import os
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import evaluer  # noqa: E402
import runner  # noqa: E402

STEPS_META = [
    ("etape_03_code_verse", 1, "Code Verse UEFN", "Priorité 1 · Langage rare", ".verse"),
    ("etape_02a_plan_2d", 2, "Plan 2D (4 couches)", "Priorité 2 · Spatial", ".json"),
    ("etape_06_critique_visuel", 3, "Critique visuel", "Priorité 3 · Vision", ".json"),
    ("etape_01_brief", 4, "Chasse au flou & Brief", "Vague 2 · Contradictions", ".json"),
    ("etape_04_corrections_playtest", 5, "Corrections Playtest", "Vague 2 · Patch plan", ".json"),
    ("etape_02a_bibles_gameplay", 6, "Bibles & Catalogue fermé", "Vague 2 · Anti-invention", ".json"),
    ("etape_02b_prompts_images", 7, "Prompts Images DA", "Vague 3 · Petit modèle", ".json"),
    ("etape_07_finitions_audio_lumiere", 8, "Finitions & Mémoire", "Vague 3 · Arbitrage", ".json"),
]
STEP_EXT = {s[0]: s[4] for s in STEPS_META}
VOTES_PATH = os.path.join(ROOT, "votes.json")


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_votes():
    if os.path.isfile(VOTES_PATH):
        try:
            with open(VOTES_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"votes": []}


def save_votes(doc):
    with open(VOTES_PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)


def get_step_versions(step_dir):
    vdir = os.path.join(step_dir, "versions")
    vers = []
    if os.path.isdir(vdir):
        for fn in sorted(os.listdir(vdir)):
            if fn.endswith("_PROMPT.md"):
                vers.append(fn.replace("_PROMPT.md", ""))
    return vers


def build_copy_bundle(step_id):
    step_dir = os.path.join(ROOT, step_id)
    text, images = runner.build_step_payload(step_dir)
    if images:
        names = ", ".join(f"teste/{step_id}/ressources/{im[0]}" for im in images)
        text += f"\n\n[IMPORTANT VISION] Pense à joindre aussi les images : {names}\n"
    return text


def evaluate_all_runs():
    rows = []
    for step, _, _, _, _ in STEPS_META:
        fn = evaluer.EVALUATORS[step]
        res_dir = os.path.join(ROOT, step, "resultats")
        if not os.path.isdir(res_dir):
            continue
        for name in sorted(os.listdir(res_dir)):
            if name.startswith(".") or name.endswith(".meta.json") or name.lower().startswith("readme"):
                continue
            full = os.path.join(res_dir, name)
            if not os.path.isfile(full):
                continue
            version, ide, model = evaluer.parse_filename(name)
            score, verdict, obs, tags, preview = fn(full)
            meta = evaluer.load_meta(full)
            with open(full, "r", encoding="utf-8", errors="replace") as f:
                raw_content = f.read()
            rows.append({
                "id": f"{step}::{name}",
                "step": step,
                "version": version,
                "ide": ide,
                "model": model,
                "file": name,
                "score": score,
                "verdict": verdict,
                "obs": obs,
                "tags": tags,
                "meta": meta,
                "preview": preview,
                "raw": raw_content[:20000],
            })
    return rows


def sync_markdown_and_arena():
    # Maintient CLASSEMENT.md et ARENE_AVEUGLE.html synchronisés avec le disque
    evaluer.main()


def build_overview_payload():
    rows = evaluate_all_runs()
    votes_doc = load_votes()
    win_counts = Counter(v.get("winner_id") for v in votes_doc.get("votes", []) if v.get("winner_id"))

    steps_payload = []
    for step_id, order, title, badge, ext in STEPS_META:
        step_dir = os.path.join(ROOT, step_id)
        prompt_path = os.path.join(step_dir, "PROMPT.md")
        with open(prompt_path, "r", encoding="utf-8") as f:
            prompt_md = f.read()

        res_dir = os.path.join(step_dir, "ressources")
        resources = []
        if os.path.isdir(res_dir):
            for name in sorted(os.listdir(res_dir)):
                full = os.path.join(res_dir, name)
                if not os.path.isfile(full):
                    continue
                is_img = os.path.splitext(name)[1].lower() in (".png", ".jpg", ".jpeg", ".webp")
                resources.append({
                    "name": name,
                    "is_image": is_img,
                    "url": f"/api/resource/{step_id}/{urllib.parse.quote(name)}",
                    "content": None if is_img else open(full, "r", encoding="utf-8", errors="replace").read(),
                })

        step_runs = [r for r in rows if r["step"] == step_id]
        by_ver = defaultdict(list)
        for r in step_runs:
            by_ver[r["version"]].append(r)

        version_stats = []
        for ver, grp in sorted(by_ver.items()):
            admis = sum(1 for x in grp if x["verdict"] == "ADMIS")
            tc = Counter(t for x in grp for t in x["tags"])
            version_stats.append({
                "version": ver,
                "total": len(grp),
                "admis": admis,
                "pass_rate": int(round(100 * admis / len(grp))),
                "avg_score": int(round(sum(x["score"] for x in grp) / len(grp))),
                "recurring_errors": [
                    {"tag": k, "count": v, "is_prompt_bug": v >= 2}
                    for k, v in tc.most_common(6)
                ],
            })

        saved_versions = get_step_versions(step_dir)
        # Suggérer la version courante (plus haute trouvée ou v1)
        all_vers = sorted(set(saved_versions) | set(by_ver.keys()))
        current_ver = all_vers[-1] if all_vers else "v1"

        steps_payload.append({
            "id": step_id,
            "order": order,
            "title": title,
            "badge": badge,
            "ext": ext,
            "prompt_md": prompt_md,
            "copy_bundle": build_copy_bundle(step_id),
            "resources": resources,
            "saved_versions": saved_versions,
            "current_version": current_ver,
            "version_stats": version_stats,
            "runs_count": len(step_runs),
            "admis_count": sum(1 for x in step_runs if x["verdict"] == "ADMIS"),
        })

    for r in rows:
        r["arena_wins"] = win_counts.get(r["id"], 0)

    return {
        "updated_at": now_utc(),
        "providers": sorted(runner.PROVIDERS.keys()),
        "steps": steps_payload,
        "runs": rows,
        "votes_count": len(votes_doc.get("votes", [])),
    }


DASHBOARD_HTML = r"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Prompt Lab UEFN — Banc d'essai &amp; Amélioration v1 → vN</title>
<style>
  :root {
    --bg: #F5F3EE;
    --surface: #FFFFFF;
    --elev: #EFECE4;
    --side: #181A1C;
    --side-txt: #ECEAE4;
    --side-muted: #9BA1A8;
    --txt: #17191C;
    --muted: #5B6068;
    --border: #DDD8CC;
    --border-s: #C5BEB0;
    --accent: #C84B28;
    --accent-h: #A93B1D;
    --accent-soft: #FBECE7;
    --pass: #1D7F54;
    --pass-bg: #E5F5ED;
    --warn: #B77213;
    --warn-bg: #FDF3E2;
    --fail: #C23630;
    --fail-bg: #FCE9E8;
    --mono: ui-monospace, 'JetBrains Mono', SFMono-Regular, Menlo, monospace;
    --sans: 'Space Grotesk', system-ui, -apple-system, sans-serif;
  }
  [data-theme="dark"] {
    --bg: #121416;
    --surface: #1A1D20;
    --elev: #22262A;
    --side: #0D0F10;
    --txt: #F1EFEA;
    --muted: #9CA3AF;
    --border: #2C3036;
    --border-s: #3E444C;
    --accent: #E07A3B;
    --accent-h: #C86529;
    --accent-soft: #332219;
    --pass: #34B37A;
    --pass-bg: #132B21;
    --warn: #E3A038;
    --warn-bg: #2E2312;
    --fail: #E05A52;
    --fail-bg: #321817;
  }
  * { box-sizing: border-box; }
  body { margin:0; font-family:var(--sans); background:var(--bg); color:var(--txt); font-size:14px; line-height:1.45; }
  .shell { display:grid; grid-template-columns:270px 1fr; min-height:100vh; }
  .sidebar { background:var(--side); color:var(--side-txt); padding:18px 14px; display:flex; flex-direction:column; gap:6px; position:sticky; top:0; height:100vh; overflow-y:auto; }
  .brand { padding:2px 8px 14px; border-bottom:1px solid rgba(255,255,255,0.09); margin-bottom:8px; }
  .brand h1 { margin:0; font-size:16px; display:flex; justify-content:space-between; align-items:center; }
  .brand span { font-size:10px; font-family:var(--mono); padding:2px 6px; border-radius:4px; background:rgba(255,255,255,0.1); color:var(--side-muted); }
  .brand p { margin:4px 0 0; font-size:11px; color:var(--side-muted); }
  .step-btn { width:100%; border:none; background:transparent; color:var(--side-txt); text-align:left; padding:9px 10px; border-radius:7px; cursor:pointer; display:flex; flex-direction:column; gap:2px; transition:background .12s; }
  .step-btn:hover { background:rgba(255,255,255,0.08); }
  .step-btn.active { background:var(--accent); color:#FFF; }
  .step-btn .row { display:flex; justify-content:space-between; align-items:center; gap:6px; font-weight:600; font-size:13px; }
  .step-btn .sub { font-size:11px; opacity:.75; display:flex; justify-content:space-between; }
  .main { min-width:0; display:flex; flex-direction:column; }
  .topbar { background:var(--surface); border-bottom:1px solid var(--border); padding:12px 22px; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; position:sticky; top:0; z-index:10; }
  .tabs { display:inline-flex; gap:4px; background:var(--elev); padding:3px; border-radius:8px; }
  .tab { border:none; background:transparent; color:var(--muted); padding:6px 12px; border-radius:6px; font-weight:600; font-size:13px; cursor:pointer; }
  .tab.active { background:var(--surface); color:var(--txt); box-shadow:0 1px 2px rgba(0,0,0,0.08); }
  .content { padding:20px 24px; max-width:1380px; width:100%; }
  .panel { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:18px; margin-bottom:16px; }
  .panel-h { display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:12px; }
  .panel-h h2, .panel-h h3 { margin:0; font-size:15px; }
  .muted { color:var(--muted); font-size:12px; }
  .mono { font-family:var(--mono); }
  .grid-2 { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
  .grid-3 { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
  .grid-4 { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; }
  .btn { display:inline-flex; align-items:center; gap:6px; padding:7px 13px; border-radius:6px; border:1px solid var(--border-s); background:var(--surface); color:var(--txt); font:inherit; font-size:13px; font-weight:600; cursor:pointer; }
  .btn:hover:not(:disabled) { background:var(--elev); }
  .btn-primary { background:var(--accent); border-color:var(--accent); color:#FFF; }
  .btn-primary:hover:not(:disabled) { background:var(--accent-h); }
  .btn-pass { background:var(--pass); border-color:var(--pass); color:#FFF; }
  .btn-sm { padding:4px 9px; font-size:12px; }
  .badge { display:inline-flex; align-items:center; gap:4px; font-family:var(--mono); font-size:11px; font-weight:600; padding:2px 7px; border-radius:5px; background:var(--elev); color:var(--txt); }
  .badge.pass { background:var(--pass-bg); color:var(--pass); }
  .badge.warn { background:var(--warn-bg); color:var(--warn); }
  .badge.fail { background:var(--fail-bg); color:var(--fail); }
  .badge.accent { background:var(--accent-soft); color:var(--accent); }
  .input, .select, .textarea { width:100%; padding:8px 10px; border-radius:6px; border:1px solid var(--border-s); background:var(--surface); color:var(--txt); font:inherit; font-size:13px; }
  .textarea { min-height:180px; resize:vertical; font-family:var(--mono); font-size:12px; line-height:1.5; }
  .field { display:flex; flex-direction:column; gap:4px; margin-bottom:10px; }
  .field label { font-size:11px; font-weight:700; color:var(--muted); text-transform:uppercase; letter-spacing:.04em; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th { text-align:left; font-size:11px; text-transform:uppercase; letter-spacing:.04em; color:var(--muted); padding:8px 9px; background:var(--elev); border-bottom:1px solid var(--border-s); }
  td { padding:9px; border-bottom:1px solid var(--border); vertical-align:top; }
  .meter { height:8px; background:var(--elev); border-radius:4px; overflow:hidden; margin-top:6px; }
  .meter > div { height:100%; background:var(--pass); transition:width .25s; }
  .meter.low > div { background:var(--fail); }
  .meter.mid > div { background:var(--warn); }
  .kpi-card { background:var(--elev); border:1px solid var(--border); border-radius:8px; padding:12px; }
  .res-img { width:100%; border-radius:6px; border:1px solid var(--border); }
  .code-box { background:#16181A; color:#ECEAE4; font-family:var(--mono); font-size:12px; padding:12px; border-radius:7px; overflow:auto; max-height:360px; white-space:pre-wrap; word-break:break-word; }
  .toast { position:fixed; bottom:18px; right:18px; background:var(--side); color:var(--side-txt); padding:10px 15px; border-radius:8px; font-size:13px; font-weight:600; z-index:99; box-shadow:0 8px 24px rgba(0,0,0,0.25); }
  .toast.err { background:var(--fail); color:#FFF; }
  @media (max-width:960px) { .shell { grid-template-columns:1fr; } .sidebar { position:static; height:auto; } .grid-2, .grid-3, .grid-4 { grid-template-columns:1fr; } }
</style>
</head>
<body>
<div class="shell">
  <aside class="sidebar">
    <div class="brand">
      <h1>Prompt Lab <span>UEFN</span></h1>
      <p>Améliore les prompts (v1 → vN) pour ≥ 80 % de réussite multi-LLM</p>
    </div>
    <div id="stepList"></div>
    <div style="margin-top:auto; padding-top:12px; border-top:1px solid rgba(255,255,255,0.09); font-size:11px; color:var(--side-muted);">
      <div id="globalStats">Chargement...</div>
    </div>
  </aside>

  <div class="main">
    <header class="topbar">
      <div>
        <strong id="stepHeading" style="font-size:16px;">Prompt Lab</strong>
        <span id="stepBadge" class="badge accent" style="margin-left:8px;"></span>
      </div>
      <div class="tabs">
        <button class="tab active" data-tab="lab">1 · Prompt &amp; Tests</button>
        <button class="tab" data-tab="diag">2 · Diagnostic v1 → vN</button>
        <button class="tab" data-tab="arena">3 · Arène Aveugle A/B</button>
      </div>
      <div style="display:flex; gap:8px;">
        <button id="copyAllBtn" class="btn btn-primary btn-sm">Copier Prompt + Ressources</button>
        <button id="themeBtn" class="btn btn-sm">Thème</button>
      </div>
    </header>
    <main class="content" id="view"></main>
  </div>
</div>
<div id="toast" class="toast" style="display:none;"></div>

<script>
let DATA = null;
let selectedStepId = 'etape_03_code_verse';
let activeTab = 'lab';
let inspectedRunId = null;
let chronoStart = null, chronoTimer = null, chronoElapsed = 0;
let arenaPairs = [], arenaIdx = 0, arenaRevealed = false;

function toast(msg, isErr=false) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.className = 'toast' + (isErr ? ' err' : '');
  el.style.display = 'block';
  clearTimeout(window._t);
  window._t = setTimeout(() => el.style.display = 'none', 3600);
}

function esc(s) {
  return String(s ?? '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

async function api(path, opts={}) {
  const res = await fetch(path, opts);
  const j = await res.json();
  if (!res.ok || j.error) throw new Error(j.error || ('HTTP ' + res.status));
  return j;
}

async function refresh() {
  DATA = await api('/api/overview');
  renderSidebar();
  renderMain();
}

function currentStep() {
  return DATA.steps.find(s => s.id === selectedStepId) || DATA.steps[0];
}

function renderSidebar() {
  const list = document.getElementById('stepList');
  list.innerHTML = DATA.steps.map(s => {
    const latest = s.version_stats[s.version_stats.length - 1];
    const rate = latest ? `${latest.pass_rate}% (${latest.admis}/${latest.total})` : '0 run';
    return `<button class="step-btn ${s.id === selectedStepId ? 'active' : ''}" onclick="selectStep('${s.id}')">
      <div class="row"><span>${s.order}. ${esc(s.title)}</span><span class="mono" style="font-size:10px;">${s.current_version}</span></div>
      <div class="sub"><span>${esc(s.badge)}</span><span class="mono">${rate}</span></div>
    </button>`;
  }).join('');

  const totalRuns = DATA.runs.length;
  const totalAdmis = DATA.runs.filter(r => r.verdict === 'ADMIS').length;
  document.getElementById('globalStats').innerHTML = `Total : <strong>${totalRuns} runs</strong> · ${totalAdmis} ADMIS · ${DATA.votes_count} votes A/B`;
}

window.selectStep = (id) => {
  selectedStepId = id;
  inspectedRunId = null;
  arenaRevealed = false;
  renderSidebar();
  renderMain();
};

function renderMain() {
  const s = currentStep();
  document.getElementById('stepHeading').textContent = `${s.order}. ${s.title}`;
  document.getElementById('stepBadge').textContent = `${s.badge} · ${s.current_version}`;
  document.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b.dataset.tab === activeTab));

  const view = document.getElementById('view');
  if (activeTab === 'lab') view.innerHTML = renderLab(s);
  else if (activeTab === 'diag') view.innerHTML = renderDiag(s);
  else view.innerHTML = renderArena(s);
}

function renderLab(s) {
  const stepRuns = DATA.runs.filter(r => r.step === s.id);
  const nextVerNum = parseInt((s.current_version || 'v1').replace(/\D/g, '') || '1', 10) + 1;
  const nextVer = 'v' + nextVerNum;

  return `
  <div class="grid-2" style="align-items:start;">
    <div>
      <div class="panel">
        <div class="panel-h">
          <div>
            <h2>PROMPT.md (${esc(s.current_version)})</h2>
            <div class="muted">Modifie le prompt après chaque vague d'erreurs pour créer la ${nextVer}.</div>
          </div>
          <div style="display:flex; gap:6px; align-items:center;">
            <input id="saveVerInput" class="input mono" value="${nextVer}" style="width:74px;" title="Nom de la nouvelle version sauvegardée"/>
            <button class="btn btn-primary btn-sm" onclick="savePrompt()">Sauver &amp; Archiver</button>
          </div>
        </div>
        <textarea id="promptEditor" class="textarea" style="min-height:290px;">${esc(s.prompt_md)}</textarea>
        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:8px; flex-wrap:wrap; gap:8px;">
          <span class="muted">Versions archivées : ${s.saved_versions.length ? s.saved_versions.map(v=>`<code>${v}</code>`).join(', ') : 'aucune (v1 initiale)'}</span>
          <button class="btn btn-sm" onclick="copyBundle()">📋 Copier Prompt + Ressources</button>
        </div>
      </div>

      <div class="panel">
        <div class="panel-h"><h3>Ressources incluses (${s.resources.length})</h3><span class="muted">Incluses automatiquement dans le bouton Copier</span></div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          ${s.resources.map(r => r.is_image
            ? `<div><div class="mono" style="font-size:11px; margin-bottom:4px;">${esc(r.name)}</div><img class="res-img" src="${r.url}" alt="${esc(r.name)}"/></div>`
            : `<details><summary class="mono" style="cursor:pointer; font-size:12px;">${esc(r.name)}</summary><pre class="code-box" style="max-height:180px; margin-top:6px;">${esc(r.content)}</pre></details>`
          ).join('')}
        </div>
      </div>
    </div>

    <div>
      <div class="panel">
        <div class="panel-h">
          <div>
            <h2>Déposer un résultat d'IDE (notation instantanée)</h2>
            <div class="muted">Colle la sortie de Claude Code, Antigravity, Codex, Qwen, Cursor…</div>
          </div>
          <div style="display:flex; gap:6px; align-items:center;">
            <span id="chronoDisplay" class="badge mono">${chronoElapsed.toFixed(1)}s</span>
            <button class="btn btn-sm" onclick="toggleChrono()">${chronoStart ? '⏹ Stop' : '⏱ Chrono'}</button>
          </div>
        </div>

        <form onsubmit="submitIdeResult(event)">
          <div class="grid-3">
            <div class="field"><label>Version prompt</label><input id="fVer" class="input mono" value="${esc(s.current_version)}" required/></div>
            <div class="field"><label>IDE / Outil</label><input id="fIde" class="input" placeholder="claudecode, codex, qoder..." value="claudecode" required/></div>
            <div class="field"><label>Modèle</label><input id="fModel" class="input" placeholder="sonnet-4, qwen3-coder..." required/></div>
          </div>
          <div class="grid-4">
            <div class="field"><label>Temps (s)</label><input id="fSec" type="number" step="0.1" class="input mono" value="${chronoElapsed ? chronoElapsed.toFixed(1) : ''}" placeholder="auto"/></div>
            <div class="field"><label>Tokens out</label><input id="fTokOut" type="number" class="input mono" placeholder="auto"/></div>
            <div class="field"><label>Coût ($)</label><input id="fCost" type="number" step="0.0001" class="input mono" placeholder="opt."/></div>
            <div class="field"><label>Essais</label><input id="fAtt" type="number" class="input mono" value="1" min="1"/></div>
          </div>
          <div class="field">
            <label>Réponse brute du modèle (${esc(s.ext)})</label>
            <textarea id="fContent" class="textarea" style="min-height:150px;" placeholder="Colle ici le JSON ou le code Verse généré par le modèle..." required></textarea>
          </div>
          <button type="submit" class="btn btn-primary">Enregistrer &amp; Noter sur /100 →</button>
        </form>
      </div>

      <div class="panel">
        <div class="panel-h">
          <h3>Lancer en direct par API (optionnel)</h3>
          <span class="muted">Mesure temps + tokens + coût exacts sans copier-coller</span>
        </div>
        <form onsubmit="runViaApi(event)">
          <div class="grid-3">
            <div class="field">
              <label>Provider API</label>
              <select id="apiProv" class="select">${DATA.providers.map(p=>`<option value="${p}">${p}</option>`).join('')}</select>
            </div>
            <div class="field"><label>Version</label><input id="apiVer" class="input mono" value="${esc(s.current_version)}"/></div>
            <div class="field"><label>Clé API (optionnel si env)</label><input id="apiKey" type="password" class="input mono" placeholder="sk-... (jamais sauvée)"/></div>
          </div>
          <div class="field">
            <label>Modèles (séparés par virgule)</label>
            <input id="apiModels" class="input mono" placeholder="ex: qwen/qwen3-coder, openai/gpt-4.1-mini" required/>
          </div>
          <button id="btnRunApi" type="submit" class="btn">Lancer le benchmark API</button>
        </form>
      </div>
    </div>
  </div>

  <div class="panel">
    <div class="panel-h"><h3>Résultats enregistrés sur cette étape (${stepRuns.length})</h3></div>
    ${renderRunsTable(stepRuns)}
  </div>
  ${inspectedRunId ? renderInspectPanel(stepRuns.find(r=>r.id===inspectedRunId)) : ''}`;
}

function renderRunsTable(runs) {
  if (!runs.length) return `<p class="muted" style="margin:0;">Aucun résultat encore sur cette étape. Utilise le bouton « Copier Prompt + Ressources » puis colle la sortie à droite.</p>`;
  return `<div style="overflow-x:auto;"><table>
    <thead><tr><th>Ver.</th><th>IDE / API</th><th>Modèle</th><th>Score</th><th>Verdict</th><th>Temps</th><th>Tokens</th><th>Observations</th><th>Actions</th></tr></thead>
    <tbody>${runs.map(r => `<tr>
      <td class="mono">${esc(r.version)}</td>
      <td class="mono">${esc(r.ide)}</td>
      <td><strong>${esc(r.model)}</strong></td>
      <td class="mono"><strong>${r.score}/100</strong></td>
      <td><span class="badge ${r.verdict==='ADMIS'?'pass':'fail'}">${r.verdict}</span></td>
      <td class="mono">${r.meta.duration_s != null ? r.meta.duration_s+'s' : '—'}</td>
      <td class="mono">${r.meta.tokens_out != null ? (r.meta.tokens_estimated?'~':'')+r.meta.tokens_out : '—'}</td>
      <td style="font-size:12px;">${esc(r.obs)}</td>
      <td style="white-space:nowrap;">
        <button class="btn btn-sm" onclick="inspectRun('${esc(r.id)}')">Voir</button>
        <button class="btn btn-sm" onclick="deleteRun('${esc(r.step)}','${esc(r.file)}')">✕</button>
      </td>
    </tr>`).join('')}</tbody>
  </table></div>`;
}

function renderInspectPanel(run) {
  if (!run) return '';
  return `<div class="panel">
    <div class="panel-h">
      <div><h3>Inspection : ${esc(run.version)} · ${esc(run.ide)} / ${esc(run.model)} (${run.score}/100)</h3><div class="muted">${esc(run.obs)}</div></div>
      <button class="btn btn-sm" onclick="inspectRun(null)">Fermer</button>
    </div>
    <div class="grid-2">
      <div><div class="muted" style="margin-bottom:6px;font-weight:700;">APERÇU VISUEL / STRUCTURÉ</div>${run.preview || '<p class="muted">Pas d\'aperçu</p>'}</div>
      <div><div class="muted" style="margin-bottom:6px;font-weight:700;">SORTIE BRUTE (${esc(run.file)})</div><pre class="code-box">${esc(run.raw)}</pre></div>
    </div>
  </div>`;
}

function renderDiag(s) {
  const stats = s.version_stats;
  return `
  <div class="panel">
    <div class="panel-h">
      <div><h2>Robustesse du prompt par version (${esc(s.title)})</h2>
      <div class="muted">Objectif : passer au-dessus de <strong>80 % de modèles ADMIS</strong>. Une erreur vue sur ≥ 2 modèles = défaut du prompt à corriger.</div></div>
    </div>
    ${!stats.length ? '<p class="muted">Lance au moins 2 modèles en v1 pour voir apparaître le diagnostic prompt vs modèle.</p>' : `
      <div class="grid-3">
        ${stats.map(vs => {
          const cls = vs.pass_rate >= 80 ? '' : vs.pass_rate >= 50 ? 'mid' : 'low';
          return `<div class="kpi-card">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <strong class="mono" style="font-size:16px;">${esc(vs.version)}</strong>
              <span class="badge ${vs.pass_rate>=80?'pass':vs.pass_rate>=50?'warn':'fail'}">${vs.pass_rate}% ADMIS (${vs.admis}/${vs.total})</span>
            </div>
            <div class="muted" style="margin-top:4px;">Score moyen : <strong>${vs.avg_score}/100</strong></div>
            <div class="meter ${cls}"><div style="width:${vs.pass_rate}%;"></div></div>
            <div style="margin-top:10px; font-size:12px;">
              ${vs.recurring_errors.length ? vs.recurring_errors.map(e => `
                <div style="margin-bottom:4px;">
                  <span class="badge ${e.is_prompt_bug?'fail':'warn'}">${e.is_prompt_bug ? 'DÉFAUT PROMPT' : '1 modèle'} · ${e.count}×</span>
                  <span class="mono">${esc(e.tag)}</span>
                </div>`).join('') : '<span style="color:var(--pass);font-weight:600;">Aucune erreur récurrente ✓</span>'}
            </div>
          </div>`;
        }).join('')}
      </div>
    `}
  </div>

  <div class="panel">
    <div class="panel-h"><h3>Vue globale — Toutes étapes &amp; versions</h3></div>
    <table>
      <thead><tr><th>Étape</th><th>Version</th><th>Testés</th><th>ADMIS</th><th>Taux réussite</th><th>Score moyen</th><th>Erreurs récurrentes</th></tr></thead>
      <tbody>
        ${DATA.steps.flatMap(st => st.version_stats.map(vs => `<tr>
          <td><strong>${st.order}. ${esc(st.title)}</strong></td>
          <td class="mono">${esc(vs.version)}</td>
          <td class="mono">${vs.total}</td>
          <td class="mono">${vs.admis}</td>
          <td><span class="badge ${vs.pass_rate>=80?'pass':vs.pass_rate>=50?'warn':'fail'}">${vs.pass_rate} %</span></td>
          <td class="mono">${vs.avg_score}/100</td>
          <td style="font-size:12px;">${vs.recurring_errors.map(e=>`${e.tag} (${e.count}×)`).join(', ') || '—'}</td>
        </tr>`)).join('') || '<tr><td colspan="7" class="muted">Aucun run enregistré.</td></tr>'}
      </tbody>
    </table>
  </div>`;
}

function buildArenaPairs(s) {
  const admis = DATA.runs.filter(r => r.step === s.id && r.verdict === 'ADMIS');
  const pairs = [];
  for (let i = 0; i < admis.length; i++)
    for (let j = i + 1; j < admis.length; j++)
      pairs.push([admis[i], admis[j]]);
  return { admis, pairs };
}

function renderArena(s) {
  const { admis, pairs } = buildArenaPairs(s);
  arenaPairs = pairs;
  if (arenaIdx >= pairs.length) arenaIdx = 0;

  if (admis.length < 2) {
    return `<div class="panel"><h2>Arène Aveugle A/B — ${esc(s.title)}</h2>
      <p class="muted">Il faut au moins <strong>2 candidats ADMIS</strong> sur cette étape pour lancer un duel aveugle (actuellement : ${admis.length}).</p></div>`;
  }

  const [a, b] = pairs[arenaIdx];
  const ranked = [...admis].sort((x, y) => (y.arena_wins || 0) - (x.arena_wins || 0));

  return `
  <div class="panel">
    <div class="panel-h">
      <div><h2>Arène Aveugle A/B — Duel ${arenaIdx+1} / ${pairs.length}</h2>
      <div class="muted">Compare sans savoir quel modèle a produit la sortie : lequel donne le plus envie de jouer et demande le moins de retouches ?</div></div>
      <button class="btn btn-sm" onclick="toggleReveal()">${arenaRevealed ? 'Masquer identités' : 'Révéler le classement'}</button>
    </div>
    <div class="grid-2">
      <div class="kpi-card" style="background:var(--surface);">
        <div class="panel-h"><strong>Candidat A ${arenaRevealed ? `(${esc(a.version)} · ${esc(a.ide)}/${esc(a.model)})` : '(anonyme)'}</strong><span class="badge pass">${a.score}/100</span></div>
        <div style="margin-bottom:12px;">${a.preview}</div>
        <button class="btn btn-primary" onclick="voteArena('${esc(a.id)}','${esc(b.id)}')">Je préfère le Candidat A</button>
      </div>
      <div class="kpi-card" style="background:var(--surface);">
        <div class="panel-h"><strong>Candidat B ${arenaRevealed ? `(${esc(b.version)} · ${esc(b.ide)}/${esc(b.model)})` : '(anonyme)'}</strong><span class="badge pass">${b.score}/100</span></div>
        <div style="margin-bottom:12px;">${b.preview}</div>
        <button class="btn btn-primary" onclick="voteArena('${esc(b.id)}','${esc(a.id)}')">Je préfère le Candidat B</button>
      </div>
    </div>
  </div>
  ${arenaRevealed ? `<div class="panel">
    <h3>Classement combiné (Technique + Tes votes A/B)</h3>
    <table><thead><tr><th>Rang</th><th>Version · IDE / Modèle</th><th>Votes A/B</th><th>Score tech</th><th>Temps</th><th>Tokens out</th></tr></thead>
    <tbody>${ranked.map((r,i)=>`<tr><td>#${i+1}</td><td><strong>${esc(r.version)} · ${esc(r.ide)} / ${esc(r.model)}</strong></td><td class="mono"><strong>${r.arena_wins}</strong></td><td class="mono">${r.score}/100</td><td class="mono">${r.meta.duration_s ?? '—'}s</td><td class="mono">${r.meta.tokens_out ?? '—'}</td></tr>`).join('')}</tbody></table>
  </div>` : ''}`;
}

window.toggleChrono = () => {
  if (chronoStart) {
    clearInterval(chronoTimer);
    chronoElapsed = (Date.now() - chronoStart) / 1000;
    chronoStart = null;
    const inp = document.getElementById('fSec');
    if (inp) inp.value = chronoElapsed.toFixed(1);
    renderMain();
  } else {
    chronoStart = Date.now();
    chronoElapsed = 0;
    chronoTimer = setInterval(() => {
      chronoElapsed = (Date.now() - chronoStart) / 1000;
      const el = document.getElementById('chronoDisplay');
      if (el) el.textContent = chronoElapsed.toFixed(1) + 's';
    }, 100);
    renderMain();
  }
};

window.copyBundle = async () => {
  const s = currentStep();
  try {
    await navigator.clipboard.writeText(s.copy_bundle);
    toast(`Prompt + ${s.resources.length} ressource(s) copiés ! Colle dans ton IDE.`);
  } catch {
    toast('Copie presse-papier refusée par le navigateur.', true);
  }
};

window.savePrompt = async () => {
  const s = currentStep();
  const content = document.getElementById('promptEditor').value;
  const newVer = document.getElementById('saveVerInput').value.trim();
  try {
    await api('/api/save-prompt', {
      method: 'POST', headers: {'Content-Type':'application/json'},
      body: JSON.stringify({ step: s.id, prompt_md: content, archive_current_as: s.current_version, next_version: newVer })
    });
    toast(`PROMPT.md sauvegardé (archive ${s.current_version} créée).`);
    await refresh();
  } catch (e) { toast(e.message, true); }
};

window.submitIdeResult = async (e) => {
  e.preventDefault();
  const s = currentStep();
  try {
    const res = await api('/api/submit-result', {
      method: 'POST', headers: {'Content-Type':'application/json'},
      body: JSON.stringify({
        step: s.id,
        version: document.getElementById('fVer').value.trim(),
        ide: document.getElementById('fIde').value.trim(),
        model: document.getElementById('fModel').value.trim(),
        duration_s: document.getElementById('fSec').value ? Number(document.getElementById('fSec').value) : null,
        tokens_out: document.getElementById('fTokOut').value ? Number(document.getElementById('fTokOut').value) : null,
        cost_usd: document.getElementById('fCost').value ? Number(document.getElementById('fCost').value) : null,
        attempts: Number(document.getElementById('fAtt').value || 1),
        content: document.getElementById('fContent').value
      })
    });
    chronoElapsed = 0;
    inspectedRunId = res.run.id;
    toast(`${res.run.verdict} — ${res.run.score}/100 (${res.run.obs})`, res.run.verdict !== 'ADMIS');
    await refresh();
  } catch (err) { toast(err.message, true); }
};

window.runViaApi = async (e) => {
  e.preventDefault();
  const s = currentStep();
  const btn = document.getElementById('btnRunApi');
  btn.disabled = true; btn.textContent = 'Exécution en cours...';
  try {
    const res = await api('/api/run-api', {
      method: 'POST', headers: {'Content-Type':'application/json'},
      body: JSON.stringify({
        step: s.id,
        version: document.getElementById('apiVer').value.trim(),
        provider: document.getElementById('apiProv').value,
        api_key: document.getElementById('apiKey').value.trim(),
        models: document.getElementById('apiModels').value.trim()
      })
    });
    toast(`${res.completed} modèle(s) évalué(s) via API !`);
    await refresh();
  } catch (err) { toast(err.message, true); }
  finally { btn.disabled = false; btn.textContent = 'Lancer le benchmark API'; }
};

window.inspectRun = (id) => { inspectedRunId = id; renderMain(); };
window.deleteRun = async (step, file) => {
  if (!confirm(`Supprimer ${file} ?`)) return;
  await api('/api/delete-result', {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({ step, file })
  });
  inspectedRunId = null;
  toast(`Supprimé : ${file}`);
  await refresh();
};
window.voteArena = async (winnerId, loserId) => {
  await api('/api/vote', {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({ step: selectedStepId, winner_id: winnerId, loser_id: loserId })
  });
  arenaIdx = (arenaIdx + 1) % Math.max(1, arenaPairs.length);
  toast('Vote enregistré !');
  await refresh();
};
window.toggleReveal = () => { arenaRevealed = !arenaRevealed; renderMain(); };

document.querySelectorAll('.tab').forEach(b => b.onclick = () => { activeTab = b.dataset.tab; renderMain(); });
document.getElementById('copyAllBtn').onclick = () => window.copyBundle();
document.getElementById('themeBtn').onclick = () => {
  const cur = document.documentElement.getAttribute('data-theme');
  document.documentElement.setAttribute('data-theme', cur === 'dark' ? 'light' : 'dark');
};

refresh();
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_body(self):
        n = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(n).decode("utf-8")) if n else {}

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/":
            body = DASHBOARD_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if parsed.path == "/api/overview":
            self._json(200, build_overview_payload())
            return
        if parsed.path.startswith("/api/resource/"):
            parts = parsed.path[len("/api/resource/"):].split("/", 1)
            if len(parts) == 2 and parts[0] in STEP_EXT:
                step, fname = parts[0], os.path.basename(urllib.parse.unquote(parts[1]))
                full = os.path.join(ROOT, step, "ressources", fname)
                if os.path.isfile(full):
                    ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
                    with open(full, "rb") as f:
                        data = f.read()
                    self.send_response(200)
                    self.send_header("Content-Type", ctype)
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                    return
        self._json(404, {"error": "Not found"})

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        try:
            body = self._read_body()
            if parsed.path == "/api/save-prompt":
                step = body["step"]
                if step not in STEP_EXT:
                    return self._json(400, {"error": "Étape inconnue"})
                step_dir = os.path.join(ROOT, step)
                prompt_path = os.path.join(step_dir, "PROMPT.md")
                archive_ver = runner.safe_slug(body.get("archive_current_as") or "v1")
                vdir = os.path.join(step_dir, "versions")
                os.makedirs(vdir, exist_ok=True)
                arch_path = os.path.join(vdir, f"{archive_ver}_PROMPT.md")
                if os.path.isfile(prompt_path) and not os.path.isfile(arch_path):
                    with open(prompt_path, "r", encoding="utf-8") as src, open(arch_path, "w", encoding="utf-8") as dst:
                        dst.write(src.read())
                with open(prompt_path, "w", encoding="utf-8") as f:
                    f.write(body["prompt_md"])
                next_ver = runner.safe_slug(body.get("next_version") or "")
                if next_ver:
                    with open(os.path.join(vdir, f"{next_ver}_PROMPT.md"), "w", encoding="utf-8") as f:
                        f.write(body["prompt_md"])
                return self._json(200, {"ok": True})

            if parsed.path == "/api/submit-result":
                step = body["step"]
                if step not in STEP_EXT:
                    return self._json(400, {"error": "Étape inconnue"})
                ver = runner.safe_slug(body.get("version") or "v1")
                ide = runner.safe_slug(body.get("ide") or "ide")
                model = runner.safe_slug(body.get("model") or "model")
                ext = STEP_EXT[step]
                base = f"{ver}__{ide}__{model}"
                res_dir = os.path.join(ROOT, step, "resultats")
                os.makedirs(res_dir, exist_ok=True)
                out_path = os.path.join(res_dir, base + ext)
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(str(body.get("content", "")).strip() + "\n")
                meta = {
                    "ts_utc": now_utc(),
                    "prompt_version": ver,
                    "ide_or_provider": ide,
                    "model": model,
                    "duration_s": body.get("duration_s"),
                    "tokens_out": body.get("tokens_out"),
                    "cost_usd": body.get("cost_usd"),
                    "attempts": body.get("attempts", 1),
                }
                with open(os.path.join(res_dir, base + ".meta.json"), "w", encoding="utf-8") as f:
                    json.dump(meta, f, ensure_ascii=False, indent=2)
                sync_markdown_and_arena()
                all_runs = evaluate_all_runs()
                run = next((r for r in all_runs if r["id"] == f"{step}::{base}{ext}"), None)
                return self._json(200, {"ok": True, "run": run})

            if parsed.path == "/api/run-api":
                step = body["step"]
                prov_name = body.get("provider", "openrouter")
                if step not in STEP_EXT or prov_name not in runner.PROVIDERS:
                    return self._json(400, {"error": "Étape ou provider invalide"})
                prov = runner.PROVIDERS[prov_name]
                api_key = (body.get("api_key") or "").strip() or (os.environ.get(prov["env"], "") if prov["env"] else "")
                if prov["env"] and not api_key:
                    return self._json(400, {"error": f"Clé API manquante ({prov['env']})"})
                models = [m.strip() for m in str(body.get("models", "")).split(",") if m.strip()]
                ver = runner.safe_slug(body.get("version") or "v1")
                user_text, images = runner.build_step_payload(os.path.join(ROOT, step))
                res_dir = os.path.join(ROOT, step, "resultats")
                os.makedirs(res_dir, exist_ok=True)
                ext = STEP_EXT[step]
                completed = 0
                for model in models:
                    if prov["kind"] == "anthropic":
                        out = runner.call_anthropic(prov["url"], api_key, model, user_text, images, 0.2, 120)
                    else:
                        out = runner.call_openai_compatible(prov["url"], api_key, model, user_text, images, 0.2, 120)
                    base = f"{ver}__{runner.safe_slug(prov_name)}__{runner.safe_slug(model)}"
                    with open(os.path.join(res_dir, base + ext), "w", encoding="utf-8") as f:
                        f.write(out["text"].strip() + "\n")
                    with open(os.path.join(res_dir, base + ".meta.json"), "w", encoding="utf-8") as f:
                        json.dump({
                            "ts_utc": now_utc(), "prompt_version": ver, "ide_or_provider": prov_name,
                            "model": model, "duration_s": out["duration_s"], "tokens_in": out["tokens_in"],
                            "tokens_out": out["tokens_out"], "cost_usd": out["cost_usd"], "attempts": 1
                        }, f, ensure_ascii=False, indent=2)
                    completed += 1
                sync_markdown_and_arena()
                return self._json(200, {"ok": True, "completed": completed})

            if parsed.path == "/api/delete-result":
                step = body["step"]
                fname = os.path.basename(body["file"])
                if step in STEP_EXT:
                    p = os.path.join(ROOT, step, "resultats", fname)
                    mp = os.path.splitext(p)[0] + ".meta.json"
                    if os.path.isfile(p):
                        os.remove(p)
                    if os.path.isfile(mp):
                        os.remove(mp)
                    sync_markdown_and_arena()
                return self._json(200, {"ok": True})

            if parsed.path == "/api/vote":
                doc = load_votes()
                doc["votes"].append({
                    "ts_utc": now_utc(),
                    "step": body.get("step"),
                    "winner_id": body.get("winner_id"),
                    "loser_id": body.get("loser_id"),
                })
                save_votes(doc)
                return self._json(200, {"ok": True})

            return self._json(404, {"error": "Endpoint inconnu"})
        except Exception as e:
            return self._json(500, {"error": str(e)})

    def log_message(self, fmt, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description="Dashboard Prompt Lab UEFN (teste/)")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=4320)
    args = ap.parse_args()
    srv = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Prompt Lab UEFN prêt sur http://{args.host}:{args.port} (Ctrl+C pour arrêter)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()

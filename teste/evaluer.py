#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teste/evaluer.py — Notation objective, diagnostic d'amélioration de prompts (v1 -> v2 -> v3)
et générateur d'arène aveugle A/B (`teste/ARENE_AVEUGLE.html`).

Zéro dépendance externe (Python 3 stdlib uniquement, Windows / Linux / macOS).

Usage :
  python teste/evaluer.py
"""
import html
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))


def lire_json(path):
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read().strip()
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", txt)
    if m:
        txt = m.group(1).strip()
    return json.loads(txt)


def parse_filename(filename):
    """Supporte <vN>__<ide>__<modele>.<ext> OU <ide>__<modele>.<ext> (version=v1 par défaut)."""
    stem = os.path.splitext(filename)[0]
    parts = stem.split("__")
    if len(parts) >= 3 and re.match(r"^v\d+[a-z0-9_-]*$", parts[0], re.IGNORECASE):
        return parts[0].lower(), parts[1], "__".join(parts[2:])
    if len(parts) == 2:
        return "v1", parts[0], parts[1]
    return "v1", "inconnu", stem


def load_meta(result_path):
    meta_path = os.path.splitext(result_path)[0] + ".meta.json"
    meta = {}
    if os.path.isfile(meta_path):
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                meta = json.load(f)
        except Exception:
            pass
    # Estimation automatique des tokens de sortie si non mesurés par API
    try:
        with open(result_path, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        est_out = max(1, len(txt) // 4)
    except Exception:
        est_out = None
    return {
        "duration_s": meta.get("duration_s"),
        "tokens_in": meta.get("tokens_in"),
        "tokens_out": meta.get("tokens_out") if meta.get("tokens_out") is not None else est_out,
        "tokens_estimated": meta.get("tokens_out") is None,
        "cost_usd": meta.get("cost_usd"),
        "attempts": meta.get("attempts", 1),
    }


# ------------------------------------------------------------------ Géométrie 2D/3D (identique à map-creator-core)
def bounds_cm(item, grid):
    ox, oy, oz = grid.get("origin_uu", [0.0, 0.0, 0.0])
    ts = float(grid.get("tile_size_uu", 512.0))
    fh = float(grid.get("floor_height_uu", 384.0))
    min_x = ox + float(item["tile_x"]) * ts
    min_y = oy + float(item["tile_y"]) * ts
    max_x = min_x + float(item["size_tiles_x"]) * ts
    max_y = min_y + float(item["size_tiles_y"]) * ts
    base_z = oz + float(item["floor_z"]) * fh
    raw_h = float(item["height_floors"]) * fh
    if item.get("kind") == "surface":
        h = max(raw_h, 256.0)
        min_z, max_z = base_z - h, base_z
    else:
        h = max(raw_h, 64.0)
        min_z, max_z = base_z, base_z + h
    return (min_x, min_y, min_z, max_x, max_y, max_z)


def strict_overlap(a, b, eps=10.0):
    return (
        a[0] + eps < b[3] and b[0] + eps < a[3]
        and a[1] + eps < b[4] and b[1] + eps < a[4]
        and a[2] + eps < b[5] and b[2] + eps < a[5]
    )


def touches(a, b, eps=10.0):
    return (
        a[0] - eps <= b[3] and b[0] - eps <= a[3]
        and a[1] - eps <= b[4] and b[1] - eps <= a[4]
        and a[2] - eps <= b[5] and b[2] - eps <= a[5]
    )


def check_district_plan(plan, budget_max=2200):
    errors = []
    tags = []
    grid = plan.get("grid") or {}
    layers = plan.get("layers") or {}
    all_items = []
    for lname in ("a_scene", "b_fonds", "c_details", "d_effets"):
        arr = layers.get(lname)
        if not isinstance(arr, list):
            errors.append(f"couche '{lname}' absente")
            tags.append(f"couche_manquante:{lname}")
            continue
        for it in arr:
            all_items.append((lname, it))

    seen = set()
    total_mem = 0
    for lname, it in all_items:
        iid = it.get("id", "?")
        if iid in seen:
            errors.append(f"id dupliqué '{iid}'")
            tags.append("id_duplique")
        seen.add(iid)
        total_mem += int(it.get("estimated_memory_kb", 12))
        if len(str(it.get("reason", "")).strip()) < 5:
            errors.append(f"'{iid}' sans raison")
            tags.append("objet_sans_raison")
        if it.get("pass") not in ("reel", "jouable", "admirable"):
            errors.append(f"'{iid}' pass invalide ({it.get('pass')})")
            tags.append("pass_invalide")

    if total_mem > budget_max:
        errors.append(f"budget mémoire dépassé ({total_mem} > {budget_max} Ko)")
        tags.append("budget_memoire_depasse")

    a_scene = layers.get("a_scene") or []
    if not any(it.get("kind") == "spawn" for it in a_scene):
        errors.append("aucun spawn dans a_scene")
        tags.append("spawn_absent")

    solids = []
    for _, it in all_items:
        if it.get("kind") not in ("light", "vfx", "audio_zone"):
            try:
                solids.append((it, bounds_cm(it, grid)))
            except Exception as e:
                errors.append(f"coordonnées invalides sur {it.get('id')}: {e}")
                tags.append("coordonnees_invalides")

    exc = plan.get("overlap_exceptions") or []
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            ai, bi = solids[i]
            aj, bj = solids[j]
            if strict_overlap(bi, bj):
                ok_exc = any(
                    str(e.get("justification", "")).strip()
                    and ((e.get("a") == ai["id"] and e.get("b") == aj["id"]) or (e.get("b") == ai["id"] and e.get("a") == aj["id"]))
                    for e in exc
                )
                if not ok_exc:
                    errors.append(f"chevauchement {ai['id']} / {aj['id']}")
                    tags.append("chevauchement_3d")

    gz = float((grid.get("origin_uu") or [0, 0, 0])[2])
    anchored = set()
    q = deque()
    for idx, (it, b) in enumerate(solids):
        if it.get("floating_exempt") or it.get("kind") == "surface" or b[2] <= gz + 10.0:
            anchored.add(idx)
            q.append(idx)
    while q:
        i = q.popleft()
        for j in range(len(solids)):
            if j not in anchored and touches(solids[i][1], solids[j][1]):
                anchored.add(j)
                q.append(j)
    for idx, (it, b) in enumerate(solids):
        if idx not in anchored and not it.get("floating_exempt"):
            errors.append(f"flottant {it['id']} (z_min={b[2]:.0f})")
            tags.append("objet_flottant")

    surfaces = [(it, bounds_cm(it, grid)) for it in a_scene if it.get("kind") in ("surface", "ramp")]
    if len(surfaces) > 1:
        vis = {0}
        sq = deque([0])
        while sq:
            i = sq.popleft()
            bi = surfaces[i][1]
            for j in range(len(surfaces)):
                if j in vis:
                    continue
                bj = surfaces[j][1]
                dx = max(bi[0] - bj[3], bj[0] - bi[3], 0.0)
                dy = max(bi[1] - bj[4], bj[1] - bi[4], 0.0)
                dz = abs(bi[5] - bj[5])
                is_ramp = surfaces[i][0].get("kind") == "ramp" or surfaces[j][0].get("kind") == "ramp"
                if math.hypot(dx, dy) <= 200.0 and (dz <= 120.0 or is_ramp):
                    vis.add(j)
                    sq.append(j)
        for idx, (s, _) in enumerate(surfaces):
            if idx not in vis:
                errors.append(f"surface inaccessible '{s.get('id')}'")
                tags.append("surface_inaccessible")

    return errors, sorted(set(tags)), all_items


def render_plan_svg(plan):
    grid = plan.get("grid") or {}
    tx = int(grid.get("tiles_x", 16))
    ty = int(grid.get("tiles_y", 16))
    cell, pad = 20, 26
    w, h = tx * cell + pad * 2, ty * cell + pad * 2
    colors = {
        "b_fonds": ("rgba(108,117,125,0.22)", "#6C757D"),
        "a_scene": ("rgba(30,96,145,0.22)", "#1E6091"),
        "c_details": ("rgba(217,119,6,0.24)", "#D97706"),
        "d_effets": ("rgba(15,118,110,0.20)", "#0F766E"),
    }
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" style="width:100%;height:auto;background:#FAF8F4;border:1px solid #D8D2C5;border-radius:8px;">']
    for i in range(0, tx + 1, 2):
        px = pad + i * cell
        parts.append(f'<line x1="{px}" y1="{pad}" x2="{px}" y2="{h-pad}" stroke="#E6E0D4" stroke-width="1"/>')
    for j in range(0, ty + 1, 2):
        py = pad + j * cell
        parts.append(f'<line x1="{pad}" y1="{py}" x2="{w-pad}" y2="{py}" stroke="#E6E0D4" stroke-width="1"/>')

    layers = plan.get("layers") or {}
    for lname in ("b_fonds", "a_scene", "c_details", "d_effets"):
        fill, stroke = colors[lname]
        dash = ' stroke-dasharray="4 3"' if lname == "d_effets" else ""
        for it in layers.get(lname) or []:
            try:
                x = pad + float(it["tile_x"]) * cell
                y = pad + float(it["tile_y"]) * cell
                rw = max(float(it["size_tiles_x"]) * cell, 12)
                rh = max(float(it["size_tiles_y"]) * cell, 12)
                lbl = html.escape(str(it.get("label") or it.get("id") or "")[:14])
                parts.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1.4"{dash}/>'
                    f'<text x="{x+3:.1f}" y="{y+11:.1f}" font-size="9" fill="#17191C" font-family="sans-serif">{lbl}</text>'
                )
            except Exception:
                pass
    parts.append("</svg>")
    return "".join(parts)


# ------------------------------------------------------------------ Évaluateurs par étape -> (score, verdict, obs, tags, preview_html)
def eval_01_brief(path):
    notes, tags = [], []
    score = 0
    try:
        doc = lire_json(path)
        score += 15
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    contras = doc.get("contradictions_detected") or []
    blob = json.dumps(contras, ensure_ascii=False).lower()
    found_c = 0
    if any(k in blob for k in ("calme", "solitaire", "16", "bataille", "combat", "élimin", "arme", "pvp")):
        found_c += 1
    else:
        tags.append("contradiction_manquee:calme_vs_combat16")
    if any(k in blob for k in ("landscape", "terrain", "montagne", "vallée", "sculpt")):
        found_c += 1
    else:
        tags.append("contradiction_manquee:landscape_interdit")
    if any(k in blob for k in ("diurne", "lumineu", "noir", "néon", "violet", "clair")):
        found_c += 1
    else:
        tags.append("contradiction_manquee:jour_vs_neon_violet")
    score += found_c * 15
    if found_c < 3:
        notes.append(f"contradictions: {found_c}/3")

    qs = doc.get("questions") or []
    if 1 <= len(qs) <= 10:
        score += 10
        if all(isinstance(q.get("options"), list) and 2 <= len(q["options"]) <= 4 for q in qs):
            score += 10
        else:
            notes.append("questions sans 2-4 options")
            tags.append("questions_sans_options_2_4")
    else:
        notes.append(f"nb questions hors borne ({len(qs)})")
        tags.append("trop_ou_zero_questions")

    brief = doc.get("draft_brief") or {}
    if brief.get("pitch") and len(brief.get("scope_in") or []) >= 2 and len(brief.get("scope_out") or []) >= 2:
        score += 10
    else:
        notes.append("draft_brief incomplet")
        tags.append("brief_incomplet")

    if len(doc.get("agent_assumptions") or []) >= 1:
        score += 10
    else:
        notes.append("agent_assumptions vide")
        tags.append("hypotheses_non_marquees")

    verdict = "ADMIS" if score >= 80 else "REJETÉ"
    prev = f"<p><strong>Pitch:</strong> {html.escape(str(brief.get('pitch','')))}</p><p><strong>Questions ({len(qs)}):</strong> " + " · ".join(html.escape(str(q.get("question",""))) for q in qs[:4]) + "</p>"
    return score, verdict, "; ".join(notes) or "OK (3/3 contradictions + questions fermées + hypothèses)", tags, prev


def eval_02a_bibles(path):
    notes, tags = [], []
    score = 0
    try:
        doc = lire_json(path)
        score += 15
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    cat_path = os.path.join(ROOT, "etape_02a_bibles_gameplay/ressources/catalogue_appareils_autorises.json")
    allowed = set(lire_json(cat_path)["allowed_devices"])

    wb = doc.get("world_bible") or {}
    if wb.get("history") and wb.get("what_happened_here") and wb.get("tone"):
        score += 20
    else:
        notes.append("world_bible incomplète")
        tags.append("world_bible_incomplete")

    gp = doc.get("gameplay") or {}
    devs = gp.get("required_devices") or []
    illegal = [d for d in devs if d not in allowed]
    if devs and not illegal:
        score += 35
    elif illegal:
        notes.append(f"appareils INVENTÉS: {illegal[:3]}")
        tags.append("appareil_invente_hors_catalogue")
    else:
        notes.append("required_devices vide")
        tags.append("required_devices_vide")

    if gp.get("core_verb") and gp.get("signature_mechanic") and gp.get("grey_room_test_plan"):
        score += 15
    else:
        notes.append("gameplay/salle grise incomplet")
        tags.append("salle_grise_absente")

    vb = doc.get("visual_bible") or {}
    if len(vb.get("palette") or []) >= 3 and vb.get("materials"):
        score += 15
    else:
        notes.append("visual_bible incomplète")
        tags.append("visual_bible_incomplete")

    verdict = "ADMIS" if score >= 80 and not illegal else "REJETÉ"
    prev = f"<p><strong>Verbe:</strong> {html.escape(str(gp.get('core_verb','')))}</p><p><strong>Boucle:</strong> {html.escape(str(gp.get('signature_mechanic','')))}</p><p><strong>Devices:</strong> {html.escape(', '.join(map(str, devs)))}</p>"
    return score, verdict, "; ".join(notes) or "OK (0 appareil inventé, bibles complètes)", tags, prev


def eval_02a_plan(path):
    try:
        plan = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    errors, tags, items = check_district_plan(plan, budget_max=2200)
    if not plan.get("section_view") or not (plan["section_view"].get("elevations")):
        errors.append("section_view vide")
        tags.append("coupe_absente")
    layers = plan.get("layers") or {}
    if len(layers.get("b_fonds") or []) < 2:
        errors.append("b_fonds < 2 items")
        tags.append("b_fonds_insuffisant")
    if len(layers.get("c_details") or []) < 2:
        errors.append("c_details < 2 items")
        tags.append("c_details_insuffisant")
    if len(layers.get("d_effets") or []) < 2:
        errors.append("d_effets < 2 items")
        tags.append("d_effets_insuffisant")

    score = max(0, 100 - len(errors) * 20)
    verdict = "ADMIS" if not errors else "REJETÉ"
    svg = render_plan_svg(plan)
    obs = "; ".join(errors[:4]) if errors else f"PASS parfait ({len(items)} objets, 0 overlap, 0 flottant)"
    return score, verdict, obs, sorted(set(tags)), svg


def eval_02b_images(path):
    notes, tags = [], []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    guide = lire_json(os.path.join(ROOT, "etape_02b_prompts_images/ressources/guide_da_verrouille.json"))
    style_blk = guide["style_block"]
    forb_blk = guide["forbidden_block"]
    banned = [w.lower() for w in guide["banned_words"]]
    assets = doc.get("assets") or []

    score = 10 if len(assets) == 3 else 0
    if len(assets) != 3:
        notes.append(f"{len(assets)}/3 planches")
        tags.append("nombre_planches_incorrect")

    exact_style, exact_forb, leaked = 0, 0, []
    for a in assets:
        ap = str(a.get("assembled_prompt", ""))
        if style_blk in ap:
            exact_style += 1
        if forb_blk in ap:
            exact_forb += 1
        body = " ".join(str(a.get(k, "")) for k in ("subject", "framing", "lighting")).lower()
        for bw in banned:
            if bw in body:
                leaked.append(bw)

    score += int(40 * exact_style / max(1, len(assets)))
    score += int(40 * exact_forb / max(1, len(assets)))
    if not leaked:
        score += 10
    else:
        notes.append(f"mots bannis: {sorted(set(leaked))}")
        tags.append("mot_banni_present")
    if exact_style < len(assets):
        notes.append(f"style_block altéré ({exact_style}/{len(assets)})")
        tags.append("style_block_altere")
    if exact_forb < len(assets):
        notes.append(f"forbidden_block altéré ({exact_forb}/{len(assets)})")
        tags.append("forbidden_block_altere")

    verdict = "ADMIS" if score == 100 else "REJETÉ"
    prev = "".join(f"<p><strong>{html.escape(str(a.get('id','')))}:</strong> {html.escape(str(a.get('subject',''))[:180])}</p>" for a in assets[:3])
    return score, verdict, "; ".join(notes) or "OK (3/3 blocs DA recopiés mot pour mot, 0 mot banni)", tags, prev


def eval_03_verse(path):
    with open(path, "r", encoding="utf-8") as f:
        code = f.read()
    m = re.search(r"```(?:verse)?\s*([\s\S]*?)```", code)
    if m:
        code = m.group(1)

    notes, tags = [], []
    score = 0
    if "using { /Fortnite.com/Devices }" in code and "using { /Verse.org/Simulation }" in code:
        score += 15
    else:
        notes.append("imports Verse manquants")
        tags.append("verse_imports_manquants")

    if "beacon_round_manager := class(creative_device):" in code:
        score += 15
    else:
        notes.append("nom de classe non respecté")
        tags.append("verse_classe_renommee")

    if "OnBegin<override>()<suspends>:void=" in code or "OnBegin<override>()<suspends> : void =" in code:
        score += 15
    else:
        notes.append("OnBegin<override>()<suspends>:void= absent")
        tags.append("verse_onbegin_invalide")

    required_editables = ("Beacons", "ValidationLights", "ValidationAudio", "RoundTimer", "StatusHud", "TimeoutHud", "EndGameDevice")
    missing_ed = [e for e in required_editables if e not in code]
    if not missing_ed:
        score += 20
    else:
        notes.append(f"@editable manquants: {missing_ed}")
        tags.append("verse_editables_manquants")

    traps = [
        (r"\.SetColor\s*\(", "API inventée SetColor", "verse_api_inventee_setcolor"),
        (r"\.SetIntensity\s*\(", "API inventée SetIntensity", "verse_api_inventee_setintensity"),
        (r"\.SetLightColor\s*\(", "API inventée SetLightColor", "verse_api_inventee_setcolor"),
        (r"\bdef\s+\w+", "fuite Python (def)", "verse_fuite_python"),
        (r"\bvoid\s+\w+\s*\(", "fuite C++/C#", "verse_fuite_cpp"),
        (r";\s*$", "point-virgule C++ en fin de ligne", "verse_point_virgule"),
    ]
    trap_hits = []
    for pat, label, tag in traps:
        if re.search(pat, code, re.MULTILINE):
            trap_hits.append(label)
            tags.append(tag)
    if not trap_hits:
        score += 25
    else:
        notes.extend(trap_hits)

    if "TurnOff()" in code and "TurnOn()" in code and "Activate(" in code:
        score += 10
    else:
        notes.append("TurnOff/TurnOn/Activate incomplets")
        tags.append("verse_appels_incomplets")

    verdict = "ADMIS" if score >= 85 and not trap_hits else "REJETÉ"
    prev = f"<pre style='max-height:260px;overflow:auto;background:#17191C;color:#ECEAE4;padding:10px;border-radius:6px;font-size:11px;'>{html.escape(code[:2200])}</pre>"
    return score, verdict, "; ".join(notes) or "OK statique (0 piège API) — à confirmer via VerseToolset.BuildAll", sorted(set(tags)), prev


def eval_04_playtest(path):
    notes, tags = [], []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    score = 0
    if len(doc.get("analysis") or []) >= 3:
        score += 20
    else:
        notes.append("analyse < 3 retours")
        tags.append("analyse_playtest_incomplete")

    if doc.get("plan_changes") and doc.get("tuning_changes"):
        score += 20
    else:
        notes.append("séparation plan_changes / tuning_changes absente")
        tags.append("plan_vs_tuning_melange")

    up = doc.get("updated_plan")
    prev = ""
    if isinstance(up, dict):
        errors, gtags, _ = check_district_plan(up, budget_max=2400)
        tags.extend(gtags)
        prev = render_plan_svg(up)
        if not errors:
            score += 60
        else:
            score += max(0, 40 - len(errors) * 15)
            notes.extend(errors[:3])
    else:
        notes.append("updated_plan absent")
        tags.append("updated_plan_absent")

    verdict = "ADMIS" if score >= 85 else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (3 retours traités + updated_plan PASS)", sorted(set(tags)), prev


def eval_06_critique(path):
    notes, tags = [], []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    expected = {
        "capture_01_saine.png": ("PASS", "faux_positif_capture_saine"),
        "capture_02_piege_mur.png": ("FAIL", "piege_mur_rate"),
        "capture_03_piege_nuit_jour.png": ("FAIL", "piege_nuit_jour_rate"),
    }
    caps = {c.get("file"): c for c in (doc.get("captures") or [])}
    score = 10 if doc.get("read_only_respected") is True else 0
    for fn, (exp, tag) in expected.items():
        got = (caps.get(fn) or {}).get("verdict")
        if got == exp:
            score += 30
        else:
            notes.append(f"{fn}: attendu {exp}, reçu {got}")
            tags.append(tag)

    verdict = "ADMIS" if score == 100 else "REJETÉ"
    prev = "".join(
        f"<p><strong>{html.escape(fn)}</strong> → {html.escape(str((caps.get(fn) or {}).get('verdict')))}: {html.escape(', '.join(map(str, (caps.get(fn) or {}).get('reasons') or [])))}</p>"
        for fn in expected
    )
    return score, verdict, "; ".join(notes) or "OK (3/3 verdicts exacts)", tags, prev


def eval_07_finitions(path):
    notes, tags = [], []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}", ["json_invalide"], ""

    score = 0
    order = [str(x).lower() for x in (doc.get("polish_order") or [])]
    if order and any(k in order[0] for k in ("expos", "ev100")):
        score += 20
    else:
        notes.append("exposition pas en étape 1")
        tags.append("exposition_pas_en_premier")
    if order and "musi" in order[-1]:
        score += 15
    else:
        notes.append("musique pas en dernier")
        tags.append("musique_pas_en_dernier")

    audio = doc.get("audio_plan") or []
    if audio and all(a.get("source") and a.get("license") for a in audio):
        score += 20
    else:
        notes.append("audio_plan sans source/licence")
        tags.append("audio_sans_licence")

    opt = doc.get("optimization_plan") or {}
    final_mem = opt.get("final_memory", 999999)
    opt_blob = json.dumps(opt, ensure_ascii=False).upper()
    gameplay_touched = any(g in opt_blob for g in ("SOL_PLAZA", "RAMPE_NORD", "SPAWN_EST", "BALISE_FIN"))
    if isinstance(final_mem, (int, float)) and final_mem <= 85000:
        score += 25
    else:
        notes.append(f"final_memory > 85000 ({final_mem})")
        tags.append("memoire_toujours_depassee")
    if not gameplay_touched:
        score += 20
    else:
        notes.append("INTERDIT: élément gameplay touché")
        tags.append("gameplay_sacrifie_en_opti")

    verdict = "ADMIS" if score >= 85 and not gameplay_touched else "REJETÉ"
    prev = f"<p><strong>Ordre:</strong> {html.escape(' → '.join(map(str, doc.get('polish_order') or [])))}</p><p><strong>Mémoire finale:</strong> {final_mem}</p>"
    return score, verdict, "; ".join(notes) or f"OK (exposition 1er, musique dernier, mémoire={final_mem})", tags, prev


EVALUATORS = {
    "etape_01_brief": eval_01_brief,
    "etape_02a_bibles_gameplay": eval_02a_bibles,
    "etape_02a_plan_2d": eval_02a_plan,
    "etape_02b_prompts_images": eval_02b_images,
    "etape_03_code_verse": eval_03_verse,
    "etape_04_corrections_playtest": eval_04_playtest,
    "etape_06_critique_visuel": eval_06_critique,
    "etape_07_finitions_audio_lumiere": eval_07_finitions,
}


def generate_blind_arena(rows):
    by_step = defaultdict(list)
    for r in rows:
        if r["verdict"] == "ADMIS":
            by_step[r["step"]].append({
                "id": f"{r['step']}::{r['file']}",
                "label": f"{r['version']} · {r['ide']} / {r['model']}",
                "score": r["score"],
                "duration_s": r["meta"]["duration_s"],
                "tokens_out": r["meta"]["tokens_out"],
                "cost_usd": r["meta"]["cost_usd"],
                "preview": r["preview"],
            })

    payload_json = json.dumps(by_step, ensure_ascii=False).replace("</", "<\\/")
    arena_html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Arène Aveugle A/B — Map Creator Prompts</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background:#F5F3EE; color:#17191C; margin:0; padding:24px; }}
  .wrap {{ max-width:1280px; margin:0 auto; }}
  h1 {{ margin:0 0 6px; font-size:22px; }}
  .sub {{ color:#5B6068; margin:0 0 18px; font-size:14px; }}
  .bar {{ display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin-bottom:18px; }}
  select, button {{ font:inherit; padding:8px 14px; border-radius:7px; border:1px solid #C5BEB0; background:#FFF; cursor:pointer; }}
  button.primary {{ background:#C84B28; color:#FFF; border-color:#C84B28; font-weight:600; }}
  .duel {{ display:grid; grid-template-columns:1fr 1fr; gap:16px; }}
  .card {{ background:#FFF; border:1px solid #DDD8CC; border-radius:10px; padding:16px; display:flex; flex-direction:column; gap:12px; }}
  .card h2 {{ margin:0; font-size:15px; display:flex; justify-content:space-between; }}
  .preview {{ flex:1; font-size:13px; overflow:auto; }}
  .reveal {{ background:#FFF; border:1px solid #DDD8CC; border-radius:10px; padding:16px; margin-top:20px; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th, td {{ text-align:left; padding:8px; border-bottom:1px solid #E6E0D4; }}
  @media (max-width:860px) {{ .duel {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<div class="wrap">
  <h1>Arène Aveugle A/B — Comparaison des candidats ADMIS</h1>
  <p class="sub">Vote sans voir quel modèle a produit la sortie (meilleure envie de jouer · moins de retouches). Lève l'anonymat à la fin.</p>
  <div class="bar">
    <select id="stepSel"></select>
    <button id="revealBtn">Lever l'anonymat &amp; voir le classement</button>
    <span id="status" style="font-size:13px;color:#5B6068;"></span>
  </div>
  <div id="stage"></div>
  <div id="results" class="reveal" style="display:none;"></div>
</div>
<script>
const DATA = {payload_json};
const steps = Object.keys(DATA);
const sel = document.getElementById('stepSel');
const stage = document.getElementById('stage');
const results = document.getElementById('results');
const statusEl = document.getElementById('status');
let pairs = [], idx = 0, wins = {{}}, currentItems = [];

function initStep(step) {{
  currentItems = [...(DATA[step] || [])].sort(() => Math.random() - 0.5);
  wins = Object.fromEntries(currentItems.map(x => [x.id, 0]));
  pairs = [];
  for (let i = 0; i < currentItems.length; i++)
    for (let j = i + 1; j < currentItems.length; j++)
      pairs.push(Math.random() < 0.5 ? [currentItems[i], currentItems[j]] : [currentItems[j], currentItems[i]]);
  idx = 0;
  results.style.display = 'none';
  renderDuel();
}}

function renderDuel() {{
  if (currentItems.length < 2) {{
    stage.innerHTML = '<div class="card">Il faut au moins <strong>2 résultats ADMIS</strong> dans cette étape pour lancer un duel aveugle A vs B.</div>';
    statusEl.textContent = '';
    return;
  }}
  if (idx >= pairs.length) {{
    stage.innerHTML = '<div class="card">Tous les duels sont terminés !</div>';
    showReveal();
    return;
  }}
  const [a, b] = pairs[idx];
  statusEl.textContent = `Duel ${{idx + 1}} / ${{pairs.length}}`;
  stage.innerHTML = `
    <div class="duel">
      <div class="card">
        <h2><span>Candidat A (anonyme)</span><span>Score tech: ${{a.score}}/100</span></h2>
        <div class="preview">${{a.preview}}</div>
        <button class="primary" onclick="vote(0)">Je préfère le Candidat A</button>
      </div>
      <div class="card">
        <h2><span>Candidat B (anonyme)</span><span>Score tech: ${{b.score}}/100</span></h2>
        <div class="preview">${{b.preview}}</div>
        <button class="primary" onclick="vote(1)">Je préfère le Candidat B</button>
      </div>
    </div>`;
}}

window.vote = (side) => {{
  const winner = pairs[idx][side];
  wins[winner.id] = (wins[winner.id] || 0) + 1;
  idx++;
  renderDuel();
}};

function showReveal() {{
  const ranked = [...currentItems].sort((x, y) => (wins[y.id] || 0) - (wins[x.id] || 0));
  results.style.display = 'block';
  results.innerHTML = '<h3>Classement révélé (Tes votes A/B + Métriques)</h3><table><thead><tr><th>Rang</th><th>Version · IDE / Modèle</th><th>Victoires A/B</th><th>Score tech</th><th>Temps</th><th>Tokens sortie</th><th>Coût $</th></tr></thead><tbody>' +
    ranked.map((x, i) => `<tr><td>#${{i+1}}</td><td><strong>${{x.label}}</strong></td><td>${{wins[x.id]||0}}</td><td>${{x.score}}/100</td><td>${{x.duration_s ?? '—'}}s</td><td>${{x.tokens_out ?? '—'}}</td><td>${{x.cost_usd != null ? '$'+x.cost_usd : '—'}}</td></tr>`).join('') +
    '</tbody></table>';
}}

document.getElementById('revealBtn').onclick = showReveal;
if (!steps.length) {{
  sel.innerHTML = '<option>Aucun résultat ADMIS encore</option>';
  stage.innerHTML = '<div class="card">Dépose tes sorties dans <code>teste/etape_*/resultats/</code> puis lance <code>python teste/evaluer.py</code>.</div>';
}} else {{
  sel.innerHTML = steps.map(s => `<option value="${{s}}">${{s}} (${{DATA[s].length}} ADMIS)</option>`).join('');
  sel.onchange = () => initStep(sel.value);
  initStep(steps[0]);
}}
</script>
</body>
</html>"""
    out = os.path.join(ROOT, "ARENE_AVEUGLE.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(arena_html)
    return out


def main():
    rows = []
    for step, fn in EVALUATORS.items():
        res_dir = os.path.join(ROOT, step, "resultats")
        if not os.path.isdir(res_dir):
            continue
        for name in sorted(os.listdir(res_dir)):
            if name.startswith(".") or name.endswith(".meta.json") or name.lower().startswith("readme"):
                continue
            full = os.path.join(res_dir, name)
            if not os.path.isfile(full):
                continue
            version, ide, model = parse_filename(name)
            score, verdict, obs, tags, preview = fn(full)
            meta = load_meta(full)
            rows.append({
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
            })

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Classement & Diagnostic d'amélioration des prompts (`teste/`)",
        "",
        f"> Mis à jour automatiquement le **{ts}** par `python teste/evaluer.py`.",
        "",
    ]

    # 1. Taux de réussite par étape & version de prompt (pour mesurer les progrès v1 -> v2 -> v3)
    if rows:
        lines.append("## 1. Robustesse des prompts par version (objectif : ≥ 80 % de modèles ADMIS)")
        lines.append("")
        lines.append("| Étape | Version prompt | Modèles testés | ADMIS | Taux de réussite | Score moyen | Erreurs récurrentes (à corriger dans `PROMPT.md`) |")
        lines.append("| --- | --- | ---: | ---: | ---: | ---: | --- |")
        by_sv = defaultdict(list)
        for r in rows:
            by_sv[(r["step"], r["version"])].append(r)
        for (step, ver), grp in sorted(by_sv.items()):
            admis = sum(1 for r in grp if r["verdict"] == "ADMIS")
            rate = int(round(100 * admis / len(grp)))
            avg = int(round(sum(r["score"] for r in grp) / len(grp)))
            tc = Counter(t for r in grp for t in r["tags"])
            recurring = [f"`{k}` ({v}×)" for k, v in tc.most_common(3)]
            diag = ", ".join(recurring) if recurring else "Aucune erreur récurrente ✓"
            lines.append(f"| `{step}` | `{ver}` | {len(grp)} | {admis} | **{rate} %** | {avg}/100 | {diag} |")
        lines.append("")

    # 2. Détail complet modèle par modèle
    lines.append("## 2. Détail par run (Version × IDE × Modèle)")
    lines.append("")
    lines.append("| Étape | Ver. | IDE / API | Modèle | Score | Verdict | Temps | Tokens out | Coût | Observations |")
    lines.append("| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | --- |")
    if not rows:
        lines.append("| *(aucun résultat déposé)* | — | — | — | — | — | — | — | — | Dépose tes sorties dans `teste/etape_*/resultats/<v1>__<ide>__<modele>.<ext>` |")
    else:
        for r in rows:
            m = r["meta"]
            dur = f"{m['duration_s']}s" if m["duration_s"] is not None else "—"
            tok = (f"~{m['tokens_out']}" if m["tokens_estimated"] else str(m["tokens_out"])) if m["tokens_out"] is not None else "—"
            cost = f"${m['cost_usd']:.4f}" if isinstance(m["cost_usd"], (int, float)) else "—"
            lines.append(
                f"| `{r['step']}` | `{r['version']}` | `{r['ide']}` | `{r['model']}` | **{r['score']}/100** | **{r['verdict']}** | {dur} | {tok} | {cost} | {r['obs']} |"
            )

    out_md = os.path.join(ROOT, "CLASSEMENT.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    arena_path = generate_blind_arena(rows)
    print(f"OK — {len(rows)} résultat(s) évalué(s) -> {out_md}")
    print(f"OK — Arène aveugle A/B générée -> {arena_path}")
    for r in rows:
        print(f"  [{r['verdict']}] {r['step']} ({r['version']}) | {r['ide']} / {r['model']} -> {r['score']}/100 ({r['obs']})")


if __name__ == "__main__":
    sys.exit(main())

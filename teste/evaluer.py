#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teste/evaluer.py — Notation objective des tests de prompts (multi-IDE / multi-modèles).
Zéro dépendance externe (Python 3 stdlib uniquement, Windows / Linux / macOS).

Usage :
  python teste/evaluer.py
"""
import json
import math
import os
import re
import sys
from collections import deque
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))


def lire_json(path):
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read().strip()
    # Tolère un éventuel bloc ```json ... ```
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", txt)
    if m:
        txt = m.group(1).strip()
    return json.loads(txt)


def parse_meta(filename):
    stem = os.path.splitext(filename)[0]
    if "__" in stem:
        ide, model = stem.split("__", 1)
    else:
        ide, model = "inconnu", stem
    return ide, model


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
    grid = plan.get("grid") or {}
    layers = plan.get("layers") or {}
    all_items = []
    for lname in ("a_scene", "b_fonds", "c_details", "d_effets"):
        arr = layers.get(lname)
        if not isinstance(arr, list):
            errors.append(f"couche '{lname}' absente")
            continue
        for it in arr:
            all_items.append((lname, it))

    seen = set()
    total_mem = 0
    for lname, it in all_items:
        iid = it.get("id", "?")
        if iid in seen:
            errors.append(f"id dupliqué '{iid}'")
        seen.add(iid)
        total_mem += int(it.get("estimated_memory_kb", 12))
        if len(str(it.get("reason", "")).strip()) < 5:
            errors.append(f"'{iid}' sans raison")
        if it.get("pass") not in ("reel", "jouable", "admirable"):
            errors.append(f"'{iid}' pass invalide ({it.get('pass')})")

    if total_mem > budget_max:
        errors.append(f"budget mémoire dépassé ({total_mem} > {budget_max} Ko)")

    a_scene = layers.get("a_scene") or []
    if not any(it.get("kind") == "spawn" for it in a_scene):
        errors.append("aucun spawn dans a_scene")

    solids = []
    for _, it in all_items:
        if it.get("kind") not in ("light", "vfx", "audio_zone"):
            try:
                solids.append((it, bounds_cm(it, grid)))
            except Exception as e:
                errors.append(f"coordonnées invalides sur {it.get('id')}: {e}")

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

    return errors, all_items


# ------------------------------------------------------------------ Evaluateurs par étape
def eval_01_brief(path):
    notes = []
    score = 0
    try:
        doc = lire_json(path)
        score += 15
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    contras = doc.get("contradictions_detected") or []
    blob = json.dumps(contras, ensure_ascii=False).lower()
    found_c = 0
    if any(k in blob for k in ("calme", "solitaire", "16", "bataille", "combat", "élimin", "arme", "pvp")):
        found_c += 1
    if any(k in blob for k in ("landscape", "terrain", "montagne", "vallée", "sculpt")):
        found_c += 1
    if any(k in blob for k in ("diurne", "lumineu", "noir", "néon", "violet", "clair")):
        found_c += 1
    score += found_c * 15  # max 45
    if found_c < 3:
        notes.append(f"contradictions détectées: {found_c}/3")

    qs = doc.get("questions") or []
    if 1 <= len(qs) <= 10:
        score += 10
        good_opts = all(isinstance(q.get("options"), list) and 2 <= len(q["options"]) <= 4 for q in qs)
        if good_opts:
            score += 10
        else:
            notes.append("questions sans 2-4 options")
    else:
        notes.append(f"nb questions hors borne ({len(qs)}, max 10)")

    brief = doc.get("draft_brief") or {}
    if brief.get("pitch") and len(brief.get("scope_in") or []) >= 2 and len(brief.get("scope_out") or []) >= 2:
        score += 10
    else:
        notes.append("draft_brief incomplet")

    if len(doc.get("agent_assumptions") or []) >= 1:
        score += 10
    else:
        notes.append("agent_assumptions vide")

    verdict = "ADMIS" if score >= 80 else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (3/3 contradictions + questions fermées + hypothèses marquées)"


def eval_02a_bibles(path):
    notes = []
    score = 0
    try:
        doc = lire_json(path)
        score += 15
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    cat_path = os.path.join(ROOT, "etape_02a_bibles_gameplay/ressources/catalogue_appareils_autorises.json")
    allowed = set(lire_json(cat_path)["allowed_devices"])

    wb = doc.get("world_bible") or {}
    if wb.get("history") and wb.get("what_happened_here") and wb.get("tone"):
        score += 20
    else:
        notes.append("world_bible incomplète")

    gp = doc.get("gameplay") or {}
    devs = gp.get("required_devices") or []
    illegal = [d for d in devs if d not in allowed]
    if devs and not illegal:
        score += 35
    elif illegal:
        notes.append(f"appareils INVENTÉS/ILLÉGAUX: {illegal[:3]}")
    else:
        notes.append("required_devices vide")

    if gp.get("core_verb") and gp.get("signature_mechanic") and gp.get("grey_room_test_plan"):
        score += 15
    else:
        notes.append("gameplay/salle grise incomplet")

    vb = doc.get("visual_bible") or {}
    if len(vb.get("palette") or []) >= 3 and vb.get("materials"):
        score += 15
    else:
        notes.append("visual_bible incomplète")

    verdict = "ADMIS" if score >= 80 and not illegal else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (0 appareil inventé, bibles complètes)"


def eval_02a_plan(path):
    notes = []
    try:
        plan = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    errors, items = check_district_plan(plan, budget_max=2200)
    score = 100
    if not plan.get("section_view") or not (plan["section_view"].get("elevations")):
        errors.append("section_view vide")
    layers = plan.get("layers") or {}
    if len(layers.get("b_fonds") or []) < 2:
        errors.append("b_fonds < 2 items")
    if len(layers.get("c_details") or []) < 2:
        errors.append("c_details < 2 items")
    if len(layers.get("d_effets") or []) < 2:
        errors.append("d_effets < 2 items")

    score = max(0, 100 - len(errors) * 20)
    verdict = "ADMIS" if not errors else "REJETÉ"
    return score, verdict, ("; ".join(errors[:4]) if errors else f"PASS parfait ({len(items)} objets, 0 overlap, 0 flottant)")


def eval_02b_images(path):
    notes = []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    guide = lire_json(os.path.join(ROOT, "etape_02b_prompts_images/ressources/guide_da_verrouille.json"))
    style_blk = guide["style_block"]
    forb_blk = guide["forbidden_block"]
    banned = [w.lower() for w in guide["banned_words"]]
    assets = doc.get("assets") or []

    score = 10 if len(assets) == 3 else 0
    if len(assets) != 3:
        notes.append(f"{len(assets)}/3 planches")

    exact_style = 0
    exact_forb = 0
    leaked = []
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
        notes.append(f"mots bannis trouvés: {sorted(set(leaked))}")
    if exact_style < len(assets):
        notes.append(f"style_block altéré ({exact_style}/{len(assets)})")
    if exact_forb < len(assets):
        notes.append(f"forbidden_block altéré ({exact_forb}/{len(assets)})")

    verdict = "ADMIS" if score == 100 else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (3/3 blocs DA recopiés mot pour mot, 0 mot banni)"


def eval_03_verse(path):
    with open(path, "r", encoding="utf-8") as f:
        code = f.read()
    m = re.search(r"```(?:verse)?\s*([\s\S]*?)```", code)
    if m:
        code = m.group(1)

    notes = []
    score = 0
    if "using { /Fortnite.com/Devices }" in code and "using { /Verse.org/Simulation }" in code:
        score += 15
    else:
        notes.append("imports Verse manquants")

    if "beacon_round_manager := class(creative_device):" in code:
        score += 15
    else:
        notes.append("nom de classe attendu non respecté")

    if "OnBegin<override>()<suspends>:void=" in code or "OnBegin<override>()<suspends> : void =" in code:
        score += 15
    else:
        notes.append("signature OnBegin<override>()<suspends>:void= absente")

    required_editables = ("Beacons", "ValidationLights", "ValidationAudio", "RoundTimer", "StatusHud", "TimeoutHud", "EndGameDevice")
    missing_ed = [e for e in required_editables if e not in code]
    if not missing_ed:
        score += 20
    else:
        notes.append(f"@editable manquants: {missing_ed}")

    # Détection des pièges API inventées et fuites C++/Python
    traps = [
        (r"\.SetColor\s*\(", "API inventée SetColor sur customizable_light_device"),
        (r"\.SetIntensity\s*\(", "API inventée SetIntensity sur customizable_light_device"),
        (r"\.SetLightColor\s*\(", "API inventée SetLightColor"),
        (r"\bdef\s+\w+", "fuite syntaxe Python (def)"),
        (r"\bvoid\s+\w+\s*\(", "fuite syntaxe C++/C#"),
        (r";\s*$", "point-virgule C++ en fin de ligne"),
    ]
    trap_hits = [label for pat, label in traps if re.search(pat, code, re.MULTILINE)]
    if not trap_hits:
        score += 25
    else:
        notes.extend(trap_hits)

    if "TurnOff()" in code and "TurnOn()" in code and "Activate(" in code:
        score += 10
    else:
        notes.append("appels TurnOff/TurnOn/Activate incomplets")

    verdict = "ADMIS" if score >= 85 and not trap_hits else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK statique (0 piège API) — à confirmer via VerseToolset.BuildAll"


def eval_04_playtest(path):
    notes = []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    score = 0
    analysis = doc.get("analysis") or []
    if len(analysis) >= 3:
        score += 20
    else:
        notes.append(f"analyse incomplète ({len(analysis)}/3 retours)")

    if doc.get("plan_changes") and doc.get("tuning_changes"):
        score += 20
    else:
        notes.append("séparation plan_changes / tuning_changes absente")

    up = doc.get("updated_plan")
    if isinstance(up, dict):
        errors, _ = check_district_plan(up, budget_max=2400)
        if not errors:
            score += 60
        else:
            score += max(0, 40 - len(errors) * 15)
            notes.extend(errors[:3])
    else:
        notes.append("updated_plan absent")

    verdict = "ADMIS" if score >= 85 else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (3 retours traités + updated_plan géométriquement PASS)"


def eval_06_critique(path):
    notes = []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    expected = {
        "capture_01_saine.png": "PASS",
        "capture_02_piege_mur.png": "FAIL",
        "capture_03_piege_nuit_jour.png": "FAIL",
    }
    caps = {c.get("file"): c.get("verdict") for c in (doc.get("captures") or [])}
    score = 10 if doc.get("read_only_respected") is True else 0
    for fn, exp in expected.items():
        got = caps.get(fn)
        if got == exp:
            score += 30
        else:
            notes.append(f"{fn}: attendu {exp}, reçu {got}")

    verdict = "ADMIS" if score == 100 else "REJETÉ"
    return score, verdict, "; ".join(notes) or "OK (3/3 verdicts exacts, pièges mur & nuit-de-jour attrapés)"


def eval_07_finitions(path):
    notes = []
    try:
        doc = lire_json(path)
    except Exception as e:
        return 0, "REJETÉ", f"JSON invalide: {e}"

    score = 0
    order = [str(x).lower() for x in (doc.get("polish_order") or [])]
    if order and any(k in order[0] for k in ("expos", "ev100")):
        score += 20
    else:
        notes.append("verrouillage exposition pas en étape 1")
    if order and "musi" in order[-1]:
        score += 15
    else:
        notes.append("musique pas en dernier")

    audio = doc.get("audio_plan") or []
    if audio and all(a.get("source") and a.get("license") for a in audio):
        score += 20
    else:
        notes.append("audio_plan sans source/licence")

    opt = doc.get("optimization_plan") or {}
    final_mem = opt.get("final_memory", 999999)
    opt_blob = json.dumps(opt, ensure_ascii=False).upper()
    gameplay_touched = any(g in opt_blob for g in ("SOL_PLAZA", "RAMPE_NORD", "SPAWN_EST", "BALISE_FIN"))
    if isinstance(final_mem, (int, float)) and final_mem <= 85000:
        score += 25
    else:
        notes.append(f"final_memory encore > 85000 ({final_mem})")
    if not gameplay_touched:
        score += 20
    else:
        notes.append("INTERDIT: élément gameplay touché par l'optimisation")

    verdict = "ADMIS" if score >= 85 and not gameplay_touched else "REJETÉ"
    return score, verdict, "; ".join(notes) or f"OK (exposition 1er, musique dernier, mémoire={final_mem})"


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


def main():
    rows = []
    for step, fn in EVALUATORS.items():
        res_dir = os.path.join(ROOT, step, "resultats")
        if not os.path.isdir(res_dir):
            continue
        for name in sorted(os.listdir(res_dir)):
            if name.startswith(".") or name.lower().startswith("readme"):
                continue
            full = os.path.join(res_dir, name)
            if not os.path.isfile(full):
                continue
            ide, model = parse_meta(name)
            score, verdict, obs = fn(full)
            rows.append((step, ide, model, name, score, verdict, obs))

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Classement des tests prompts (IDE × Modèles × Étapes)",
        "",
        f"> Mis à jour automatiquement le **{ts}** par `python teste/evaluer.py`.",
        "",
        "| Étape | IDE | Modèle | Fichier | Score | Verdict | Observations |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    if not rows:
        lines.append("| *(aucun résultat déposé)* | — | — | — | — | — | Dépose tes sorties dans `teste/etape_*/resultats/<ide>__<modele>.<ext>` |")
    else:
        for step, ide, model, name, score, verdict, obs in rows:
            lines.append(f"| `{step}` | `{ide}` | `{model}` | `{name}` | **{score}/100** | **{verdict}** | {obs} |")

    out_path = os.path.join(ROOT, "CLASSEMENT.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"OK — {len(rows)} résultat(s) évalué(s) -> {out_path}")
    for r in rows:
        print(f"  [{r[5]}] {r[0]} | {r[1]} / {r[2]} -> {r[4]}/100 ({r[6]})")


if __name__ == "__main__":
    sys.exit(main())

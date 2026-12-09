#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sonde_mcp.py — Sonde 100 % LECTURE SEULE des outils MCP de l'éditeur UEFN.

Récupère TOUTES les commandes MCP exposées par UEFN (0 écriture, 0 token LLM),
les compare avec la référence d'octobre 2026 (ajouts / suppressions), et les
répartit automatiquement par besoin et par phase du pipeline Map Creator v3.

Usage sur PC (avec UEFN ouvert) :
  python map-creator/compat/sonde_mcp.py

Usage hors ligne (génère la répartition depuis le snapshot d'octobre) :
  python map-creator/compat/sonde_mcp.py --from-snapshot

Options :
  --url http://127.0.0.1:8000/mcp   Endpoint MCP UEFN
  --timeout 60                      Timeout HTTP en secondes
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

COMPAT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(COMPAT_DIR, "..", ".."))
BASELINE_SNAPSHOT = os.path.join(
    REPO_ROOT, "archive", "v2-claude-scripts", "config", "mcp-inventory.snapshot.json"
)
OUT_INVENTORY = os.path.join(COMPAT_DIR, "mcp-inventory.latest.json")
OUT_REPART_JSON = os.path.join(COMPAT_DIR, "mcp-repartition.json")
OUT_REPART_MD = os.path.join(COMPAT_DIR, "mcp-repartition.md")

FORBIDDEN_TOOLS = {"GetDynamicInputSchema"}
DANGEROUS_HINTS = (
    "delete", "destroy", "remove_asset", "duplicate", "move", "rename",
    "create_folder", "execute_python", "exec_script", "run_python"
)

CATEGORIES = [
    ("01_session_etat_editeur", "Phase 0/3 · Session, Preflight & État éditeur", "Orchestrateur / Scripts preflight"),
    ("02_lecture_scene_relecture", "Toutes phases · Lecture scène, Acteurs & Relecture (Preuves)", "Scripts vérification & Validateurs"),
    ("03_pose_geometrie_graybox", "Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox)", "Outbox / Scripts pose"),
    ("04_assets_catalogue_import", "Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures", "Outbox / Phase 5 Vrais objets"),
    ("05_devices_gameplay", "Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay", "Game Designer / Outbox"),
    ("06_verse_code_build", "Phase 2A/3/5/7 · Code Verse, Compilation & Editables", "Programmeur Verse / Scripts"),
    ("07_materiaux_lumiere_captures", "Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles", "DA / Critique / Finitions"),
    ("08_persistance_save_rollback", "Toutes phases · Persistance (Save, is_dirty) & Rollback", "Outbox / Sécurité"),
    ("09_memoire_perf_terrain", "Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape)", "Optimisation / Audit"),
    ("10_dangereux_ou_interdits", "BLOQUÉ · Outils dangereux / destructifs / interdits", "Coupe-circuit (ne jamais appeler sans humain)"),
    ("11_autres_a_trier", "À examiner · Autres outils exposés par UEFN", "À classifier manuellement"),
]


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_mcp_body(text, content_type):
    if "text/event-stream" in (content_type or ""):
        last = None
        for line in text.splitlines():
            if line.startswith("data:"):
                try:
                    last = json.loads(line[5:].strip())
                except ValueError:
                    pass
        return last
    try:
        return json.loads(text)
    except ValueError:
        return {"raw": text}


class ReadOnlyMcpProbe:
    def __init__(self, url, timeout=60):
        self.url = url
        self.timeout = timeout
        self.sid = None
        self._id = 0

    def _post(self, body, sid=None):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        }
        if sid:
            headers["Mcp-Session-Id"] = sid
        req = urllib.request.Request(
            self.url,
            data=json.dumps(body).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return resp.status, resp.headers.get("mcp-session-id"), parse_mcp_body(raw, resp.headers.get("content-type", ""))
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            return e.code, None, parse_mcp_body(raw, e.headers.get("content-type", ""))

    def connect(self):
        self._id += 1
        st, sid, resp = self._post({
            "jsonrpc": "2.0",
            "id": self._id,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "map-creator-sonde", "version": "1.0"},
            },
        })
        if st != 200 or not sid:
            raise RuntimeError(f"Impossible d'ouvrir une session MCP sur {self.url} (HTTP {st}, resp={resp})")
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
        self.sid = sid
        return resp

    def rpc(self, method, params=None):
        self._id += 1
        st, _, resp = self._post({
            "jsonrpc": "2.0",
            "id": self._id,
            "method": method,
            "params": params or {},
        }, self.sid)
        if st != 200 or not isinstance(resp, dict):
            raise RuntimeError(f"Erreur RPC {method}: HTTP {st}")
        if "error" in resp:
            raise RuntimeError(f"Erreur JSON-RPC {method}: {resp['error']}")
        return resp.get("result", {})

    def call_meta(self, name, arguments=None):
        res = self.rpc("tools/call", {"name": name, "arguments": arguments or {}})
        texts = []
        for item in res.get("content") or []:
            if item.get("type") == "text":
                t = item.get("text", "")
                try:
                    texts.append(json.loads(t))
                except ValueError:
                    texts.append(t)
        return texts[0] if len(texts) == 1 else texts


def extract_toolsets_from_live(probe):
    top_tools = probe.rpc("tools/list").get("tools") or []
    top_names = [t.get("name") for t in top_tools if isinstance(t, dict)]

    # UEFN expose habituellement list_toolsets + describe_toolset (via tools/call)
    toolsets = []
    if "list_toolsets" in top_names:
        raw_ts = probe.call_meta("list_toolsets", {})
        if isinstance(raw_ts, dict):
            ts_list = raw_ts.get("toolsets") or []
        elif isinstance(raw_ts, list):
            ts_list = raw_ts
        elif isinstance(raw_ts, str):
            # Format texte/markdown UEFN actuel : "- Module.ToolsetName: description..."
            ts_list = [
                {"name": m.group(1)}
                for m in re.finditer(r"^- ([A-Za-z0-9_]+\.[A-Za-z0-9_.]+):", raw_ts, re.M)
            ]
        else:
            ts_list = []

        # UEFN 44.00+ expose describe_toolsets (pluriel, par lot avec include_schemas=True)
        prefetched = {}
        if "describe_toolsets" in top_names:
            names_to_fetch = [
                (e.get("name") if isinstance(e, dict) else str(e))
                for e in ts_list
                if not (isinstance(e, dict) and isinstance(e.get("tools"), list) and e["tools"])
            ]
            for i in range(0, len(names_to_fetch), 10):
                chunk = names_to_fetch[i:i + 10]
                try:
                    batch = probe.call_meta(
                        "describe_toolsets",
                        {"toolset_names": chunk, "include_schemas": True},
                    )
                    if isinstance(batch, dict) and isinstance(batch.get("toolsets"), dict):
                        prefetched.update(batch["toolsets"])
                except Exception as e:
                    for name in chunk:
                        prefetched[name] = {"tools": [{"name": "__describe_error__", "description": str(e)}]}

        for entry in ts_list:
            ts_name = entry.get("name") if isinstance(entry, dict) else str(entry)
            ts_desc = ""
            ts_ver = ""
            tools = []
            if isinstance(entry, dict) and isinstance(entry.get("tools"), list) and entry["tools"]:
                raw_tools = entry["tools"]
            elif ts_name in prefetched:
                desc = prefetched[ts_name]
                if isinstance(desc, dict):
                    ts_desc = (desc.get("description") or "")[:300]
                    ts_ver = desc.get("version") or ""
                    raw_tools = desc.get("tools", [])
                elif isinstance(desc, list):
                    raw_tools = desc
                else:
                    raw_tools = []
            elif "describe_toolset" in top_names:
                try:
                    desc = probe.call_meta("describe_toolset", {"toolset_name": ts_name})
                    if isinstance(desc, dict):
                        ts_desc = (desc.get("description") or "")[:300]
                        ts_ver = desc.get("version") or ""
                        raw_tools = desc.get("tools", [])
                    elif isinstance(desc, list):
                        raw_tools = desc
                    else:
                        raw_tools = []
                except Exception as e:
                    raw_tools = [{"name": "__describe_error__", "description": str(e)}]
            else:
                raw_tools = []

            for t in raw_tools:
                if isinstance(t, dict):
                    tname = t.get("name") or t.get("tool_name") or "unknown"
                    if tname.startswith(ts_name + "."):
                        tname = tname[len(ts_name) + 1:]
                    tools.append({
                        "name": tname,
                        "description": (t.get("description") or "")[:240],
                        "input_schema": t.get("inputSchema") or t.get("parameters") or {},
                        "annotations": t.get("annotations") or {},
                    })
                else:
                    tools.append({"name": str(t), "description": "", "input_schema": {}})
            toolsets.append({
                "name": ts_name,
                "version": ts_ver,
                "description": ts_desc,
                "tools": tools,
            })
    else:
        # Serveur MCP standard sans meta-toolsets : regroupe par préfixe
        grouped = {}
        for t in top_tools:
            full = t.get("name", "unknown")
            if "." in full:
                ts_name, tname = full.rsplit(".", 1)
            else:
                ts_name, tname = "DefaultToolset", full
            grouped.setdefault(ts_name, []).append({
                "name": tname,
                "description": (t.get("description") or "")[:240],
                "input_schema": t.get("inputSchema") or {},
            })
        for ts_name, tools in sorted(grouped.items()):
            toolsets.append({"name": ts_name, "tools": tools})

    return top_names, toolsets


def load_baseline_index():
    if not os.path.isfile(BASELINE_SNAPSHOT):
        return {}, []
    with open(BASELINE_SNAPSHOT, "r", encoding="utf-8") as f:
        snap = json.load(f)
    by_key = {}
    toolsets = []
    for ts in snap.get("toolsets") or []:
        short = ts["name"].split(".")[-1]
        ts_tools = []
        for t in ts.get("tools") or []:
            key = f"{short}.{t['name']}"
            by_key[key] = t
            ts_tools.append({
                "name": t["name"],
                "description": t.get("notes") or t.get("preuve_relue") or "",
                "statut_octobre": t.get("statut", "INCONNU"),
                "destructive": bool(t.get("destructive", False)),
            })
        toolsets.append({"name": ts["name"], "tools": ts_tools})
    return by_key, toolsets


def classify_tool(ts_short, tool_name, desc, baseline_entry):
    low_ts = ts_short.lower()
    # Normalise PascalCase -> snake_case pour matcher anciens et nouveaux noms UEFN
    snake_t = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", tool_name).lower()
    low_t = tool_name.lower()
    low_all = f"{low_ts} {snake_t} {(desc or '').lower()}"

    # 1. Interdits absolus ou destructifs connus
    if tool_name in FORBIDDEN_TOOLS:
        return "10_dangereux_ou_interdits", "Interdit absolu"
    if baseline_entry and baseline_entry.get("statut") == "DANGEREUX_UNTESTE":
        return "10_dangereux_ou_interdits", "Marqué DANGEREUX en octobre"
    if any(h in snake_t for h in DANGEROUS_HINTS) and "remove_from_scene" not in snake_t:
        return "10_dangereux_ou_interdits", "Nom destructif/sensible"

    # 2. Persistance & Rollback
    if any(k in snake_t for k in ("save_asset", "save_actor", "save_level", "save_current", "is_dirty", "remove_from_scene", "undo", "redo")) or "revisioncontrol" in low_ts:
        return "08_persistance_save_rollback", "Sauvegarde / état dirty / rollback / VCS"

    # 3. Mémoire, Perf & Terrain (à guetter sur les MAJ UEFN !)
    if any(k in low_ts for k in ("profiler", "memorysnapshot", "timingprofiler", "insightstarget", "materialcost")) or any(
        k in low_all for k in ("landscape", "terrain", "foliage", "hlod", "memory", "streaming", "budget")
    ):
        return "09_memoire_perf_terrain", "Mémoire / Perf / Coût matériaux / Terrain"

    # 4. Verse
    if "verse" in low_ts or "verse" in snake_t:
        return "06_verse_code_build", "Toolset Verse"

    # 5. Devices Gameplay & Joueur / Quêtes
    if any(k in low_ts for k in ("device", "fortplayer", "gameplaytags", "questeditor")) or "device" in snake_t:
        return "05_devices_gameplay", "Appareils UEFN / Gameplay / Tags"

    # 6. Matériaux, Lumière, Caméra, Captures & VFX/Audio/UI
    if any(k in low_ts for k in ("material", "texture", "light", "scenecapture", "rendertoolset", "niagara", "metasound", "soundwave", "curveatlas")) or any(
        k in snake_t for k in ("camera", "screenshot", "capture", "viewport", "material", "texture", "light", "exposure")
    ):
        return "07_materiaux_lumiere_captures", "Visuel / Caméra / Matériaux / VFX / Audio"

    # 7. Session & État éditeur
    if any(k in low_ts for k in ("session", "editorapp", "logs", "python", "aiassistant", "agentskill", "beacon", "programmatic")) or any(
        k in snake_t for k in ("cvar", "current_level", "session", "status", "log")
    ):
        return "01_session_etat_editeur", "Éditeur / Session / Logs / Skills"

    # 8. Pose géométrie / Graybox / PCG / Prefabs
    if any(k in low_ts for k in ("primitive", "geometry", "pcg", "prefab")) or any(
        k in snake_t for k in (
            "add_cube", "add_cylinder", "add_sphere", "add_cone",
            "add_to_scene_from_class", "replace_actors_with_class",
            "set_actor_transform", "set_label", "add_tag", "set_actor_folder", "set_actor_hidden",
        )
    ):
        return "03_pose_geometrie_graybox", "Pose primitive / Géométrie / PCG / Prefabs"

    # 9. Assets catalogue, Fab & Import 3D / Données
    if any(k in low_ts for k in ("asset", "staticmesh", "skeletal", "playset", "content", "fablibrary", "semanticsearch", "datatable", "curvetable")) or any(
        k in snake_t for k in ("import_file", "find_assets", "add_to_scene_from_asset", "replace_actors_with_asset", "playset", "mesh")
    ):
        return "04_assets_catalogue_import", "Catalogue / Fab / Import 3D / Tables"

    # 10. Lecture scène / Acteurs / Propriétés / Niveau
    if any(k in low_ts for k in ("scene", "level", "actor", "object", "entity")) or any(
        k in snake_t for k in ("find_actors", "get_", "list_", "bounds", "propert")
    ):
        return "02_lecture_scene_relecture", "Lecture scène / Niveau / Propriétés"

    return "11_autres_a_trier", "Hors motif standard (Sequencer/UI/Physics...)"


def build_repartition(toolsets, baseline_by_key, source_mode, endpoint):
    grouped = {cid: [] for cid, _, _ in CATEGORIES}
    live_keys = set()

    for ts in toolsets:
        short = ts["name"].split(".")[-1]
        for t in ts.get("tools") or []:
            key = f"{short}.{t['name']}"
            live_keys.add(key)
            base = baseline_by_key.get(key)
            cat_id, reason = classify_tool(short, t["name"], t.get("description", ""), base)
            status_oct = base.get("statut", "NOUVEAU") if base else "NOUVEAU"
            grouped[cat_id].append({
                "key": key,
                "toolset_full": ts["name"],
                "tool": t["name"],
                "statut_octobre": status_oct,
                "reason": reason,
                "description": (t.get("description") or "")[:160],
            })

    baseline_keys = set(baseline_by_key.keys())
    added = sorted(live_keys - baseline_keys)
    removed = sorted(baseline_keys - live_keys)

    report = {
        "generated_at": now_utc(),
        "source_mode": source_mode,
        "endpoint": endpoint,
        "stats": {
            "toolsets_count": len(toolsets),
            "tools_count": len(live_keys),
            "added_since_october": len(added),
            "removed_since_october": len(removed),
        },
        "diff_since_october": {
            "added": added,
            "removed": removed,
        },
        "categories": {
            cid: {
                "label": label,
                "owner": owner,
                "count": len(grouped[cid]),
                "tools": sorted(grouped[cid], key=lambda x: x["key"]),
            }
            for cid, label, owner in CATEGORIES
        },
    }
    return report


def render_markdown(report):
    st = report["stats"]
    lines = [
        "# Répartition des commandes MCP UEFN par besoin & étape",
        "",
        f"- **Date de sonde :** `{report['generated_at']}`",
        f"- **Mode :** `{report['source_mode']}` (`{report['endpoint']}`)",
        f"- **Total :** **{st['tools_count']} outils** répartis sur **{st['toolsets_count']} toolsets**",
        f"- **Diff vs octobre 2026 :** `+{st['added_since_october']}` nouveaux · `-{st['removed_since_october']}` disparus",
        "",
    ]

    added = report["diff_since_october"]["added"]
    removed = report["diff_since_october"]["removed"]
    if added or removed:
        lines.append("## Changements détectés depuis octobre 2026")
        if added:
            lines.append(f"- **Nouveaux outils ({len(added)}) :** " + ", ".join(f"`{k}`" for k in added[:40]))
        if removed:
            lines.append(f"- **Outils disparus ({len(removed)}) :** " + ", ".join(f"`{k}`" for k in removed[:40]))
        lines.append("")

    lines.append("## Synthèse par besoin")
    lines.append("")
    lines.append("| Catégorie | Étape / Besoin | Utilisé par | Nb outils |")
    lines.append("| --- | --- | --- | ---: |")
    for cid, label, owner in CATEGORIES:
        cnt = report["categories"][cid]["count"]
        lines.append(f"| `{cid}` | {label} | {owner} | **{cnt}** |")
    lines.append("")

    for cid, label, owner in CATEGORIES:
        cat = report["categories"][cid]
        if cat["count"] == 0:
            continue
        lines.append(f"## {label} (`{cid}` — {cat['count']} outils)")
        lines.append(f"*Responsable : {owner}*")
        lines.append("")
        lines.append("| Outil MCP | Statut oct. | Motif / Rôle |")
        lines.append("| --- | --- | --- |")
        for t in cat["tools"]:
            desc = t["description"].replace("|", "/").replace("\n", " ").strip()
            note = desc if desc else t["reason"]
            lines.append(f"| `{t['key']}` | `{t['statut_octobre']}` | {note[:110]} |")
        lines.append("")

    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Sonde MCP UEFN lecture seule + répartition par besoin")
    ap.add_argument("--url", default=os.environ.get("UEFN_MCP_URL", "http://127.0.0.1:8000/mcp"))
    ap.add_argument("--timeout", type=int, default=60)
    ap.add_argument("--from-snapshot", action="store_true", help="Mode hors ligne depuis le snapshot d'octobre")
    args = ap.parse_args()

    baseline_by_key, baseline_toolsets = load_baseline_index()

    if args.from_snapshot:
        source_mode = "offline_snapshot_oct2026"
        top_names = []
        toolsets = baseline_toolsets
        print(f"[OFFLINE] Chargé {len(toolsets)} toolsets depuis le snapshot d'octobre.")
    else:
        source_mode = "live_uefn_mcp"
        probe = ReadOnlyMcpProbe(args.url, timeout=args.timeout)
        print(f"[LIVE] Connexion lecture seule à {args.url} ...")
        try:
            init_resp = probe.connect()
            top_names, toolsets = extract_toolsets_from_live(probe)
        except Exception as e:
            print(f"ERREUR : impossible de sonder UEFN sur {args.url} -> {e}", file=sys.stderr)
            print("Astuce : vérifie qu'UEFN est ouvert avec le serveur MCP actif, ou lance avec --from-snapshot.", file=sys.stderr)
            return 2

        with open(OUT_INVENTORY, "w", encoding="utf-8") as f:
            json.dump({
                "generated_at": now_utc(),
                "endpoint": args.url,
                "initialize": init_resp,
                "top_level_tools": top_names,
                "toolsets": toolsets,
            }, f, ensure_ascii=False, indent=2)
        print(f"[LIVE] Inventaire brut écrit dans {OUT_INVENTORY}")

    report = build_repartition(toolsets, baseline_by_key, source_mode, args.url)
    with open(OUT_REPART_JSON, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    with open(OUT_REPART_MD, "w", encoding="utf-8") as f:
        f.write(render_markdown(report))

    st = report["stats"]
    print(f"OK — {st['tools_count']} outils ({st['toolsets_count']} toolsets) répartis -> {OUT_REPART_MD}")
    print(f"     Diff vs octobre : +{st['added_since_october']} nouveaux, -{st['removed_since_october']} disparus")
    for cid, label, _ in CATEGORIES:
        cnt = report["categories"][cid]["count"]
        if cnt:
            print(f"     - {cid:30s} : {cnt:3d} outils")
    return 0


if __name__ == "__main__":
    sys.exit(main())

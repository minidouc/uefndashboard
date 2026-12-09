# 🏝️ IslandForge / Map Creator v3 — Studio & Harnais UEFN

> **Un agent décide quoi faire, un script sait comment le faire, du code vérifie le résultat, et l'humain tranche.**

**Map Creator v3** est un harnais d'automatisation, un studio visuel (Web & Desktop **Tauri v2**) et un banc d'essai de prompts pour concevoir, vérifier et assembler des maps **Unreal Editor for Fortnite (UEFN 44.00)** de manière fiable, traçable et économique en tokens.

---

## 🧭 Structure du dépôt

Le dépôt est volontairement séparé entre **l'espace actif** à la racine et **les archives historiques** (`v0` à `v2`) rangées dans `archive/` :

```text
uefndashboard/
├── map-creator/          # CŒUR ACTIF (v3) : Harnais Rust + Dashboard Svelte 5 / Tauri v2 + Compat UEFN 44.00
│   ├── core/             # App Server Rust (JSON-RPC 2.0 + WS), moteur de permissions, Outbox, Validateurs 20 cas
│   ├── ui/               # Interface SYNAPSE-UEFN (Svelte 5 + Vite) + enveloppe desktop Tauri v2
│   ├── config/           # app.toml, permissions.toml, mcp_servers.toml, circuit_breakers.json
│   ├── compat/           # Sonde MCP live UEFN 44.00 (97 toolsets / 1 429 outils) + fixtures brutes
│   ├── protocol/         # Spécification App Server + schémas JSON des phases 0 → 9
│   ├── validators/       # Règles protégées + empreintes SHA-256 (MANIFEST.json)
│   └── workspace/        # Mémoire 3 niveaux (état < 20 Ko, leçons, bibliothèque) + projets actifs
│
├── teste/                # LABO PROMPTS & LEVEL DESIGN 2D
│   ├── etape_01_brief/ … etape_07_finitions_audio_lumiere/
│   ├── etape_02a_plan_2d/
│   │   ├── VISUALISEUR_2D.html        # Éditeur 2D cozy glisser-déposer (multi-étages, export JSON/PNG)
│   │   └── BENCHMARK_MODELES.md       # Benchmark anonyme M01–M09 (4 juges à l'aveugle)
│   ├── evaluer.py        # Notation automatique /100 + diagnostic d'erreurs récurrentes (v1 → vN)
│   ├── runner.py         # Runner API multi-modèles (temps, tokens, coût $)
│   ├── CLASSEMENT.md     # Tableau de robustesse généré automatiquement
│   └── ARENE_AVEUGLE.html# Arène de duels anonymes A vs B
│
├── verse-docs/           # Documentation API Verse UEFN 44.00 hors ligne (56 modules, 4 375 symboles)
├── fortnite-docs/        # Documentation Fortnite Creative / UEFN hors ligne (index + 419 fichiers)
├── videos/               # Vidéos de présentation de l'évolution du projet (v0 → v3)
└── archive/              # Anciennes générations conservées en référence (v0-skill, v1-agent-team, v2-claude-scripts)
```

---

## ⚙️ Principes clés de l'architecture v3

1. **Parcours guidé Phases `0 → 9` :**
   * *Sur papier (`0`, `1`, `2A`, `2B`)* : questionnaire, brief, bibles, salle grise, plans 2D en 4 couches (`a·Scène`, `b·Fonds`, `c·Détails`, `d·Effets`) et concept arts — l'éditeur UEFN reste fermé.
   * *En gris (`3 ⇄ 4`)* : pose graybox par lots + playtest humain jusqu'au **Verrou Gameplay**.
   * *En vrai (`2B+`, `5`, `6`, `7`, `8`, `9`)* : planches de production, vrais objets (Fortnite/Fab + héros), vérification 16 critères, finitions, optimisation mémoire et publication.
2. **Dossier d'envoi asynchrone (`outbox/`) :** les agents n'écrivent que des fichiers. Le cœur Rust vérifie le plan, envoie via MCP, enregistre la réponse brute immuable, relit l'éditeur (`FindActors` + sauvegarde OFPA `SaveActor`) et classe le lot (`validated` / `failed`).
3. **Rendre la triche impossible :** empreinte SHA-256 (`validators/MANIFEST.json`), **20 cas Golden Set** (2 sains + 18 pièges) exécutés avant chaque validation, chemins protégés `DENY` dans `permissions.toml`, et coupe-circuit MCP relu à chaque appel.
4. **Compatibilité UEFN 44.00 prouvée sur le terrain :**
   * Inventaire live sondé sur `++Fortnite+Release-44.00-CL-61084164` : **97 toolsets / 1 429 outils** ([`map-creator/compat/COMPAT_STATUS.md`](map-creator/compat/COMPAT_STATUS.md)).
   * Support natif des nouveaux namespaces C++ (`EditorToolset.LevelToolset`, `SolarisEditor.VerseSourceEditorSubsystem`, `CreativeDeviceTools.CreativeDeviceSubsystem`, `MemoryCalculationToolset`).

---

## 🚀 Démarrage rapide

### 1. Lancer le Studio **Map Creator v3** (Cœur Rust + Dashboard Svelte 5)
```bash
# Compiler le frontend Svelte 5 (1 fois, ou après modification UI)
cd map-creator/ui
npm install
npm run build

# Lancer les tests Rust puis démarrer le serveur local (http://127.0.0.1:4310)
cd ../core
cargo test
cargo run -- serve
```
* **Interface Web :** `http://127.0.0.1:4310/`
* **App Server JSON-RPC 2.0 :** `POST http://127.0.0.1:4310/rpc` · **WebSocket :** `ws://127.0.0.1:4310/ws`
* **Application Desktop (Windows) :** enveloppe Tauri v2 prête dans `map-creator/ui/src-tauri/`.

### 2. Sonder ton éditeur UEFN en lecture seule (0 écriture, 0 token)
Avec UEFN ouvert et son serveur MCP actif sur `http://127.0.0.1:8000/mcp` :
```bash
python map-creator/compat/sonde_mcp.py
```
Met à jour `mcp-inventory.latest.json`, `mcp-repartition.md` et le diff des outils.

### 3. Utiliser l'Éditeur 2D & le banc de benchmark de prompts (`teste/`)
* **Éditeur 2D cozy :** ouvre directement [`teste/etape_02a_plan_2d/VISUALISEUR_2D.html`](teste/etape_02a_plan_2d/VISUALISEUR_2D.html) dans ton navigateur (aucun serveur requis).
* **Noter des résultats multi-IDE / multi-LLM :**
  ```bash
  python teste/evaluer.py
  ```
  Met à jour [`teste/CLASSEMENT.md`](teste/CLASSEMENT.md) et l'arène anonyme [`teste/ARENE_AVEUGLE.html`](teste/ARENE_AVEUGLE.html).

---

## 📚 Documentation utile

* **Harnais v3 & commandes CLI :** [`map-creator/README.md`](map-creator/README.md)
* **Protocole App Server JSON-RPC :** [`map-creator/protocol/protocol.md`](map-creator/protocol/protocol.md)
* **Compatibilité UEFN 44.00 (Agent PC ↔ Harnais) :** [`map-creator/compat/COMPAT_STATUS.md`](map-creator/compat/COMPAT_STATUS.md) · [`map-creator/compat/mcp-repartition.md`](map-creator/compat/mcp-repartition.md)
* **Benchmarks prompts & Level Design 2D :** [`teste/README.md`](teste/README.md) · [`teste/etape_02a_plan_2d/BENCHMARK_MODELES.md`](teste/etape_02a_plan_2d/BENCHMARK_MODELES.md)
* **API Verse 44.00 hors ligne (4 375 symboles) :** [`verse-docs/README.md`](verse-docs/README.md)
* **Doc Fortnite Creative / UEFN hors ligne :** [`fortnite-docs/INDEX.md`](fortnite-docs/INDEX.md)
* **Archives v0 → v2 :** [`archive/README.md`](archive/README.md)

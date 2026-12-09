# 🏝️ IslandForge / Map Creator — Projet en cours de construction (WIP)

> **Statut : Début du projet / R&D active.**
> Ce dépôt est un laboratoire de travail pour construire, étape par étape, un système de création de maps **UEFN** assisté par IA. Certaines briques tournent déjà, beaucoup sont encore en cours de test ou à écrire à la main.

**Principe visé :** *un agent décide quoi faire, un script sait comment le faire, du code vérifie le résultat, et l'humain tranche.*

---

## 📍 Où en est le projet (état réel)

| Brique | État actuel | Détails |
|---|---|---|
| **Sonde MCP UEFN 44.00** | ✅ Fonctionne | Inventaire live récupéré (**97 toolsets / 1 429 outils**) et quelques lectures/écritures unitaires prouvées (`map-creator/compat/`). |
| **Docs UEFN & Verse 44.00 hors ligne** | ✅ Extrait | 56 modules Verse (4 375 symboles) + doc Fortnite locale pour éviter les hallucinations d'API. |
| **Éditeur 2D & premiers benchmarks prompts** | 🔄 En cours | Éditeur 2D (`VISUALISEUR_2D.html`) + premiers tests de plans 2D sur `novastar-ep1-terre` et benchmark anonyme `M01–M09`. |
| **Harnais v3 (`map-creator/`)** | 🧪 Prototype (hors ligne) | Cœur Rust + interface Svelte 5 / Tauri v2 testés en mode **simulateur** ; pas encore validés sur une vraie map complète dans UEFN 44.00. |
| **Prompts de chaque étape (Phases 0 → 9)** | 🛠️ À écrire / affiner | Approche manuelle étape par étape, en commençant par la boucle **Plan 2D → Graybox dans UEFN**. |
| **Pipeline complète (0 → 9) sur une vraie map** | ❌ Pas encore faite | Aucune map n'a encore traversé toute la chaîne de bout en bout. |
| **Terrain (Landscape) & HLOD via MCP** | ❌ Sans solution | Toujours 0 outil exposé dans le MCP UEFN 44.00. |

---

## 🧭 Contenu du dépôt

```text
uefndashboard/
├── map-creator/          # Prototype du harnais v3 (cœur Rust, UI Svelte/Tauri, sonde & compat UEFN 44.00)
├── teste/                # Labo de tests de prompts, éditeur 2D (VISUALISEUR_2D.html) et benchmarks (M01–M09)
├── verse-docs/           # API Verse UEFN 44.00 extraite localement (56 modules, 4 375 symboles)
├── fortnite-docs/        # Copie locale de la doc Fortnite Creative / UEFN
└── archive/              # Essais précédents conservés en référence (v0-skill, v1-agent-team, v2-claude-scripts)
```

---

## 🔧 Commandes utiles en cours de dev

### Sonder le MCP de ton éditeur UEFN (lecture seule)
```bash
python map-creator/compat/sonde_mcp.py
```

### Ouvrir l'éditeur 2D (sans serveur)
Ouvre directement [`teste/etape_02a_plan_2d/VISUALISEUR_2D.html`](teste/etape_02a_plan_2d/VISUALISEUR_2D.html) dans ton navigateur.

### Lancer le prototype du harnais (`map-creator/`)
```bash
cd map-creator/ui && npm install && npm run build
cd ../core && cargo test && cargo run -- serve
```
*(Serveur local sur `http://127.0.0.1:4310`, en mode simulateur par défaut.)*

---

## 📂 Liens directs

* État compatibilité UEFN 44.00 : [`map-creator/compat/COMPAT_STATUS.md`](map-creator/compat/COMPAT_STATUS.md)
* Benchmarks Level Design 2D : [`teste/etape_02a_plan_2d/BENCHMARK_MODELES.md`](teste/etape_02a_plan_2d/BENCHMARK_MODELES.md)
* Doc Verse 44.00 hors ligne : [`verse-docs/README.md`](verse-docs/README.md)
* Archives v0 → v2 : [`archive/README.md`](archive/README.md)

# Banc de test & Benchmark des prompts UEFN (`teste/`)

Ce dossier contient **les prompts prêts à copier-coller de chaque étape du pipeline Map Creator v3** avec **toutes leurs ressources autonomes**, pour tester et comparer :
- plusieurs **modèles** (propriétaires & ouverts, petits / moyens / grands),
- plusieurs **IDE / harnais** (Claude Code, Qoder, Cursor, Codex, Antigravity, OpenRouter, etc.).

---

## Mode d'emploi en 3 étapes

1. **Choisis une étape** (ex. `etape_03_code_verse/` ou `etape_02a_plan_2d/`).
2. **Donne `PROMPT.md` + les fichiers de `ressources/`** à ton IDE / modèle.
3. **Dépose la réponse brute du modèle** dans `etape_XX/resultats/` en la nommant :
   ```text
   <ide>__<modele>.<ext>
   ```
   Exemples :
   - `teste/etape_02a_plan_2d/resultats/cursor__claude-sonnet-4.json`
   - `teste/etape_02a_plan_2d/resultats/qoder__qwen3-coder.json`
   - `teste/etape_03_code_verse/resultats/claude-code__opus.verse`
   - `teste/etape_06_critique_visuel/resultats/antigravity__gemini-pro.json`

4. **Lance la notation automatique** (Python 3 standard, zéro dépendance, Windows / Linux / macOS) :
   ```bash
   python teste/evaluer.py
   ```
   Le script note objectivement tous les fichiers déposés et met à jour **[CLASSEMENT.md](CLASSEMENT.md)** (`Score / 100`, `ADMIS` / `REJETÉ`, erreurs précises).

---

## Les 8 étapes de test incluses

| Dossier | Phase pipeline | Rôle testé | Ce qui est piégé / mesuré | Format sortie |
|---|---|---|---|---|
| `etape_01_brief/` | Phase 1 | Directeur créatif | 3 contradictions cachées + 2 « Je ne sais pas » | `.json` |
| `etape_02a_bibles_gameplay/` | Phase 2A (1) | Directeur créatif + Game designer | Catalogue d'appareils fermé (détecte les devices inventés) | `.json` |
| `etape_02a_plan_2d/` | Phase 2A (2) | Level designer *(priorité spatiale)* | Grille 512/384 uu, 4 couches, 0 overlap, 0 flottant, accessibilité, raisons | `.json` |
| `etape_02b_prompts_images/` | Phase 2B / 2B+ | Concepteur d'images *(petit modèle)* | Recopie mot pour mot du bloc de style & bloc d'interdits | `.json` |
| `etape_03_code_verse/` | Phase 2A / 3 | Programmeur Verse *(priorité langage rare)* | Syntaxe Verse, API réelles, piège `customizable_light_device` | `.verse` |
| `etape_04_corrections_playtest/` | Phase 4 | Game + Level designer | Retours humains traduits en patch de plan valide | `.json` |
| `etape_06_critique_visuel/` | Phase 2B / 6 | Critique visuel *(priorité vision)* | 3 captures PNG (1 saine + 2 pièges : mur & nuit en plein jour) | `.json` |
| `etape_07_finitions_audio_lumiere/` | Phase 7 & 8 | DA + Audio + Orchestrateur | Exposition verrouillée, musique en dernier, réduction mémoire sans casser le gameplay | `.json` |

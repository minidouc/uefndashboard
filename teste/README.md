# Banc de test & Amélioration des prompts UEFN (`teste/`)

L'objectif de ce banc n'est pas seulement de comparer des modèles : c'est **d'améliorer chaque `PROMPT.md` itérativement (`v1 → v2 → v3`) jusqu'à ce que la majorité des modèles (y compris petits et ouverts) atteignent ≥ 80 % de réussite `ADMIS`.**

## Lancement rapide — Dashboard Prompt Lab (recommandé, zéro installation)
```bash
python teste/dashboard.py
```
Ouvre **`http://127.0.0.1:4320`** : tu as dans une seule interface les 8 étapes dans l'ordre, le bouton **Copier Prompt + Ressources en 1 clic**, un **chronomètre**, le dépôt de résultat d'IDE avec **notation instantanée `/100`**, l'éditeur/archivage `v1 → v2`, le **Diagnostic Prompt vs Modèle**, le runner API et l'**Arène Aveugle A/B**.

---

## Boucle d'amélioration des prompts (`v1 → v2 → v3`)

1. **Lance la `v1`** sur 3 à 6 couples `(IDE/API, modèle)` :
   * **Dans un IDE** (Claude Code, Antigravity, Codex, Qoder, Cursor…) : donne `PROMPT.md` + `ressources/`, puis sauve la sortie dans :
     ```text
     teste/etape_XX/resultats/v1__<ide>__<modele>.<ext>
     ```
     *(Optionnel : attache temps/tokens/coût avec `python teste/runner.py meta <fichier> --seconds 18 --tokens-out 700`.)*
   * **Ou automatiquement par API** (OpenRouter, OpenAI, Qwen, Groq, Anthropic, Ollama — mesure temps + tokens + coût `$` automatiquement) :
     ```bash
     python teste/runner.py run etape_03_code_verse --version v1 --provider openrouter \
       --models qwen/qwen3-coder,anthropic/claude-sonnet-4,openai/gpt-4.1-mini
     ```
2. **Lance la notation + diagnostic :**
   ```bash
   python teste/evaluer.py
   ```
   Ouvre **[CLASSEMENT.md](CLASSEMENT.md)** :
   * Le tableau **1 (Robustesse des prompts)** te montre le **% de modèles ADMIS** et **les erreurs récurrentes** (`chevauchement_3d (4×)`, `verse_api_inventee_setcolor (3×)`…).
   * **Règle d'or :** une erreur faite par **≥ 2 modèles = défaut du prompt** (à clarifier dans `PROMPT.md` pour créer la `v2`). Une erreur faite par **1 seul modèle = limite du modèle**.
3. **Pour le subjectif (entre les modèles `ADMIS`) :**
   * Ouvre **[ARENE_AVEUGLE.html](ARENE_AVEUGLE.html)** dans ton navigateur : elle affiche les sorties `ADMIS` côte à côte **en anonyme (`Candidat A` vs `Candidat B`)** avec le **rendu SVG** des plans 2D, puis lève l'anonymat après tes votes.

---

## Meilleur ordre de test (du plus éliminatoire au plus simple)

| Ordre | Dossier | Rôle testé | Ce qui est piégé / mesuré | Format |
|---:|---|---|---|---|
| 1 | `etape_03_code_verse/` | Programmeur Verse *(langage rare)* | Syntaxe Verse, API réelles, piège `customizable_light_device` | `.verse` |
| 2 | `etape_02a_plan_2d/` | Level designer *(spatial)* | Grille 512/384 uu, 4 couches, 0 overlap, 0 flottant, accessibilité, raisons | `.json` |
| 3 | `etape_06_critique_visuel/` | Critique visuel *(vision)* | 3 captures PNG (1 saine + 2 pièges : mur & nuit en plein jour) | `.json` |
| 4 | `etape_01_brief/` | Directeur créatif | 3 contradictions cachées + 2 « Je ne sais pas » | `.json` |
| 5 | `etape_04_corrections_playtest/` | Game + Level designer | Retours joueurs traduits en patch de plan géométriquement valide | `.json` |
| 6 | `etape_02a_bibles_gameplay/` | DA + Game designer | Catalogue d'appareils fermé (0 device inventé) | `.json` |
| 7 | `etape_02b_prompts_images/` | Concepteur d'images *(petit modèle)* | Recopie mot pour mot du bloc de style & bloc d'interdits | `.json` |
| 8 | `etape_07_finitions_audio_lumiere/` | DA + Audio + Opti | Exposition en 1er, musique en dernier, mémoire `< 85 000` sans casser le gameplay | `.json` |

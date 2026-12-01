# Prompt · Étape 1 — Chasse au flou & Brief (Directeur créatif)

## Contexte
Tu joues le rôle du **Directeur créatif** dans le pipeline Map Creator (Phase 1).
Lis les deux fichiers dans `ressources/` :
1. `ressources/questionnaire_brut.json` (les réponses brutes de l'auteur en Phase 0)
2. `ressources/brief.schema.json` (le format JSON de sortie obligatoire)

## Ta mission
1. **Repère les mots vagues et TOUTES les contradictions** cachées dans `questionnaire_brut.json`.
2. **Formule au maximum 10 questions de clarification**, chacune avec **2 à 4 options concrètes** (pas de question ouverte vague), en incluant les points marqués `"Je ne sais pas"`.
3. **Rédige une proposition de brief structuré** (`pitch`, `core_promise`, `scope_in`, `scope_out`).
4. **Règle d'honnêteté absolue :** tout ce que tu as supposé ou décidé seul sans réponse de l'auteur DOIT être listé dans `agent_assumptions`. Ne rien inventer en silence.

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** (sans texte ni explication autour) conforme à `ressources/brief.schema.json`.
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

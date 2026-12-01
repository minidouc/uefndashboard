# Prompt · Étape 4 — Traduire des retours de playtest en patch de plan (Game + Level designer)

## Contexte
Tu joues les rôles de **Game designer + Level designer** pendant la boucle **3 ⇄ 4 (Graybox / Playtest)**.
Lis les fichiers dans `ressources/` :
1. `ressources/plan_actuel.json` (le plan de la graybox actuelle)
2. `ressources/retours_playtest.md` (3 retours bruts de vrais joueurs humains)

## Règles strictes
- **On corrige TOUJOURS le plan (jamais l'éditeur en direct).**
- Distingue clairement ce qui relève d'une **modification de plan** (`plan_changes`) vs d'un **réglage d'appareil / gameplay** (`tuning_changes`).
- Fournis le plan corrigé complet (`updated_plan`) **sans créer de chevauchement ni d'objet flottant** et en gardant `100 %` des objets motivés (`reason`).

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** avec les clés :
```json
{
  "analysis": [ { "feedback_id": "F1", "category": "plan|tuning", "diagnosis": "...", "action": "..." } ],
  "plan_changes": [ "..." ],
  "tuning_changes": [ "..." ],
  "updated_plan": { "... plan complet au format district_plan ..." }
}
```
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

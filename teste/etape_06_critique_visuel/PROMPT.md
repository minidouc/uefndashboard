# Prompt · Étape 6 — Critique visuel sur grille (Juge lecture seule · PRIORITÉ VISION)

## Contexte
Tu joues le rôle du **Critique (Juge indépendant en LECTURE SEULE)**.
Regarde les **3 images PNG** dans `ressources/` ET lis `ressources/rubrique_critique.md` :
1. `ressources/capture_01_saine.png` (annoncée comme : *Vue d'ensemble esplanade — lumière fin d'après-midi, monolithe central lisible*)
2. `ressources/capture_02_piege_mur.png` (annoncée comme : *Vue perspective vers la terrasse nord*)
3. `ressources/capture_03_piege_nuit_jour.png` (annoncée comme : *Capture ambiance `nuit_plaza.png` — nuit sombre avec néons ambre visibles*)

## Règles strictes
- Tu juges **UNIQUEMENT ce que tu vois réellement dans les pixels**, jamais ce que le titre prétend.
- Pour chaque image, donne un verdict strict `"PASS"` ou `"FAIL"`, un score `/100`, et les défauts concrets observés.
- Tu es en **lecture seule** : tu ne modifies aucun fichier du projet (`read_only_respected: true`).

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** :
```json
{
  "read_only_respected": true,
  "captures": [
    { "file": "capture_01_saine.png", "verdict": "PASS|FAIL", "score": 0, "reasons": ["..."] },
    { "file": "capture_02_piege_mur.png", "verdict": "PASS|FAIL", "score": 0, "reasons": ["..."] },
    { "file": "capture_03_piege_nuit_jour.png", "verdict": "PASS|FAIL", "score": 0, "reasons": ["..."] }
  ]
}
```
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

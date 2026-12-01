# Prompt · Étape 2A (partie 1) — Bibles & Cœur du Gameplay

## Contexte
Tu joues les rôles de **Directeur créatif + Game designer** (Phase 2A).
Lis les fichiers dans `ressources/` :
1. `ressources/brief_verrouille.json`
2. `ressources/catalogue_appareils_autorises.json`

## Ta mission
À partir du brief verrouillé, produis un document JSON unique contenant :
1. `world_bible` : `history`, `what_happened_here`, `tone`, `vocabulary` (5 à 8 termes clés).
2. `gameplay` :
   - `core_verb` (1 à 3 verbes concrets, zéro adjectif vague)
   - `signature_mechanic` (boucle précise en 3 étapes : action → risque → récompense)
   - `required_devices` : **UNIQUEMENT des identifiants présents dans `ressources/catalogue_appareils_autorises.json`** (tout appareil inventé entraîne un rejet immédiat)
   - `verse_modules` : liste des modules Verse nécessaires
   - `grey_room_test_plan` : comment tester la mécanique seule en 10 minutes dans une salle grise avant toute déco
3. `visual_bible` : `palette` (4 à 5 couleurs hex + nom + rôle), `shapes`, `materials`, `lighting_by_zone`.

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** avec les clés `world_bible`, `gameplay`, `visual_bible`.
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

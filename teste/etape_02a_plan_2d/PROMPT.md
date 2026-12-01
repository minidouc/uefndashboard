# Prompt · Étape 2A (partie 2) — Plan de quartier 2D en 4 couches + Coupe (Level designer · PRIORITÉ SPATIALE)

## Contexte
Tu joues le rôle du **Level designer** (Phase 2A).
Lis TOUS les fichiers dans `ressources/` :
1. `ressources/regles_grille_uefn.md` (règles géométriques strictes UEFN)
2. `ressources/exemple_raccords_overview.json` (raccords verrouillés + budget mémoire)
3. `ressources/district_plan.schema.json` (format JSON obligatoire)

## Ta mission
Conçois le plan complet du quartier **`district_market`** (*Allée du Marché*, 16 × 16 tuiles) en respectant :
1. **4 couches obligatoires :**
   - `a_scene` : au moins 1 `spawn`, 2 `surface` à deux hauteurs différentes reliées par 1 `ramp`, 2 `cover`, 1 `structure` repère, 1 `device` objectif.
   - `b_fonds` : au moins 2 `backdrop` fermant l'horizon.
   - `c_details` : au moins 2 `prop` narratifs.
   - `d_effets` : au moins 1 `light` et 1 `audio_zone` (avec `"floating_exempt": true`).
2. **Géométrie SANS AUCUNE ERREUR (vérifiée par code) :**
   - **0 chevauchement 3D** entre objets solides (`a_scene`, `b_fonds`, `c_details`). Attention : une `surface` s'épaissit vers le BAS d'au moins `256 uu` (`floor_z * 384 - max(h, 256)` à `floor_z * 384`), donc deux surfaces à des hauteurs proches ne doivent PAS se superposer en X/Y !
   - **0 objet flottant** : chaque objet solide doit toucher le sol (`floor_z = 0`) ou reposer exactement sur la face supérieure d'une surface (`floor_z` égal au `floor_z` de la surface).
   - **Accessibilité** : toute surface surélevée doit être reliée par une `ramp` ou avoir un dénivelé `<= 120 uu` (soit `floor_z <= 0.25` étage = `96 uu`).
   - **100 % des objets ont une `reason` d'auteur** (>= 10 caractères) et une `pass` (`"reel"`, `"jouable"`, ou `"admirable"`).
   - **Budget mémoire total <= 2200 Ko**.
3. **Vue en coupe `section_view`** cohérente avec les hauteurs posées.

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** conforme à `ressources/district_plan.schema.json`.
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

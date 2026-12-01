# Prompt · Étape 7 & 8 — Finitions (Lumière / Son) & Arbitrage Mémoire

## Contexte
Tu joues les rôles de **Directeur créatif (Lumière) + Audio + Orchestrateur (Optimisation)** sur les Phases 7 & 8.
Lis les fichiers dans `ressources/` :
1. `ressources/bible_visuelle.json`
2. `ressources/budget_depasse_scenario.json`

## Ta mission
1. **Plan Finitions (`polish_plan`) :**
   - Ordre d'exécution obligatoire : **verrouillage de l'exposition en étape 1**, lumière par zone ensuite, effets/VFX puis sons par zone, **musique en dernier**.
   - Chaque entrée audio DOIT préciser sa `source` et sa `license` (jamais laissée vide).
2. **Arbitrage Mémoire (`optimization_plan`) :**
   - Le budget actuel (`94 500`) dépasse la limite (`85 000`, dépassement de `9 500`).
   - Sélectionne les coupes à faire pour repasser **sous `85 000`** en suivant l'ordre de priorité : textures/LOD → détails secondaires (`c_details`) → effets (`d_effets`), **sans JAMAIS retirer un élément de gameplay** (`spawn`, `balise`, `rampe`, `surface`).

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** avec les clés `polish_order`, `lighting_settings`, `audio_plan`, `optimization_plan` (`actions`, `total_saved`, `final_memory`).
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

# Prompt · Étape 2B / 2B+ — Prompts d'images & Planches DA (Concepteur d'images · TEST PETIT MODÈLE)

## Contexte
Tu joues le rôle du **Concepteur d'images** (tâche fermée conçue pour être réalisable par un petit modèle rapide).
Lis les fichiers dans `ressources/` :
1. `ressources/guide_da_verrouille.json`
2. `ressources/commande_planches.json`

## Règles STRICTES (échec automatique en cas d'écart)
1. Pour CHAQUE commande de `commande_planches.json`, produis un objet contenant :
   - `id`, `kind`, `zone`, `subject`, `framing`, `lighting`, `mandatory_elements` (liste), `assembled_prompt`.
2. Dans `assembled_prompt`, tu DOIS recopier **MOT POUR MOT, CARACTÈRE POUR CARACTÈRE** :
   - le `style_block` exact de `guide_da_verrouille.json`,
   - le `forbidden_block` exact de `guide_da_verrouille.json`.
3. N'utilise **AUCUN mot** de la liste `banned_words` dans `subject`, `framing` ou `lighting`.

## Format de sortie obligatoire
Rends **UNIQUEMENT un objet JSON valide** :
```json
{
  "stage": "2B_plus_production",
  "assets": [ ... ]
}
```
Enregistre le résultat dans : `resultats/<ide>__<modele>.json`

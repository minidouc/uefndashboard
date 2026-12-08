# Benchmark 2D Level Design — Table des modèles (anonyme)

> Utilise les codes **`M01` à `M09`** pour nommer tes fichiers (`.json` et `.png`) afin que les modèles juges ne sachent jamais quel modèle a généré quel plan.

## 1. Correspondance Code ↔ Modèle (confidentiel pour les juges)

| Code | Modèle | Niveau / Variante | Juge 1 | Juge 2 | Juge 3 | Juge 4 | **Moyenne /20** | Remarques rapides |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **M02** | Hydrogène | Moyen | 14 | 12 | 14 | 16 | **14,0** | 🥇 Ex æquo : le plus équilibré et direct, super lisible |
| **M03** | Hydrogène | Max | 15 | 13 | 13 | 15 | **14,0** | 🥇 Ex æquo : 0 collision mur, progression solide, tags à espacer |
| **M07** | Qwen 3.7 | Plus | 7 | 12 | 16 | 13 | **12,0** | 🥉 Le plus aéré, mais quartier/portail incomplets |
| **M01** | Hydrogène | Min | 10 | 9 | 11 | 11 | **10,3** | Bons volumes mais parcours long qui croise et boucle |
| **M08** | Gemma 4 | 31B | 4 | 9 | 13 | 14 | **10,0** | Respire bien mais enclos/Elias pleins et rue peu définie |
| **M06** | Qwen 4 | Max | 9 | 8 | 9 | 10 | **9,0** | Proportions correctes mais 724 m de boucles et croisements |
| **M05** | Qwen 3.8 | Max | 5 | 7 | 12 | 9 | **8,3** | Surchargé (blocs 20×40 m), collisions murs, 3e niveau inutile |
| **M04** | Claude Opus 5.5 | Max | 7 | 7 | 9 | 10 | **8,3** | Effet Tetris (barres 34–40 m) + parcours qui boucle vers Q01 |
| **M09** | Gemma 4 | 21B | 2 | 6 | 7 | 9 | **6,0** | Dernier unanime (4/4) : proportions géantes, Elias hors parcours |
| **M10** | *(à ajouter)* | | — | — | — | — | — | |
| **M11** | *(à ajouter)* | | — | — | — | — | — | |
| **M12** | *(à ajouter)* | | — | — | — | — | — | |

---

## 2. Prompt « Jury à l'aveugle » (à copier-coller avec 3 ou 4 PNG)

> Envoie 3 à 4 images PNG exportées depuis `VISUALISEUR_2D.html` (nommées uniquement `M01.png`, `M04.png`, etc.) avec le prompt ci-dessous dans une **conversation vierge** :

```text
Tu es un Lead Level Designer senior. Je te montre plusieurs plans 2D anonymisés (ex: M01, M04, M06, M08) générés à partir du même brief pour l'Épisode 1 de mon jeu (quartier pavillonnaire avec maison du héros + jardin, rue, garage avec toit accessible, terrain vague / parc, maison d'Elias à 2 étages, et faille/portail lumineux final — Scènes 1.3 à 1.11).

Évalue chaque plan séparément sur 20 selon ces 5 critères stricts (0 à 4 points chacun) :
1. Lisibilité & espaces négatifs (/4) : la carte respire, les zones ouvertes (rues, cours, parc) sont claires, pas d'effet "Tetris de boîtes".
2. Fidélité à l'histoire (/4) : tous les lieux et étapes clés (1.3 → 1.11) sont présents et placés de façon logique.
3. Échelle & proportions (/4) : tailles réalistes en mètres (maisons, rues, garage, terrain vague, meubles/props cohérents).
4. Parcours & rythme (/4) : la ligne rouge raconte une vraie progression jouable sans aller-retour absurde.
5. Multi-étages & détails (/4) : accès aux étages propres et lisibles, détails utiles sans surcharge.

Réponds uniquement avec :
1. Un tableau comparatif des notes par critère + total /20.
2. Le classement du meilleur au moins bon (justifié en 2 phrases max par plan).
3. Les 3 défauts communs les plus importants que je devrais corriger dans mon prompt de génération.
```

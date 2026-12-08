# Prompt v2 (Calibré 21B–31B · M08 / M09) — Plan 2D Multi-Étages · Novastar Épisode 1

Tu es un **Level Designer**. Produis **UNIQUEMENT un objet JSON valide** (aucun texte avant ou après, pas de commentaires) représentant un **plan 2D vu du dessus en mètres réels (`1 = 1 m`)** sur un repère `160 × 100 m` (`x = 0` Ouest → `160` Est ; `y = 0` Nord → `100` Sud).

---

## 1. RÈGLES CRITIQUES (À RESPECTER STRICTEMENT)

1. **PLEIN vs CREUX (interdit de faire des blocs pleins géants)** :
   - **Bâtiment de décor non visitable** (immeubles, commerces, garage RdC) = **1 rectangle plein** dans `masses`, taille **entre `6 m` et `16 m`** max. **Aucune `masse` ne doit dépasser `18 m` de largeur ou de hauteur.**
   - **Lieu visitable intérieur** (Entrepôt `E`, Maison d'Elias `M`) = **JAMAIS un rectangle plein !** Construis-le avec **4 murs fins (`0.6 m` d'épaisseur)** en laissant une **ouverture de porte vide (`2 m` à `4 m`)** pour entrer et sortir.
   - **Terrain vague (`T`), rues et cours** = **Espace VIDE** (aucune `masse` dessus).

2. **CARTE DÉCOUPÉE EN 4 BANDES D'OUEST EN EST (`X` croissant)** :
   - **Bande 1 · Quartier du héros (`x = 8..50`)** :
     - Rue principale horizontale **100 % vide** entre `y = 32` et `y = 40` (`8 m` de large).
     - Nord de la rue (`y = 14..30`) : Immeuble du héros (`14 × 10 m`), Épicerie (`10 × 8 m`), Boulangerie (`10 × 8 m`) séparés par des ruelles vides de `3 m`.
     - Sud de la rue (`y = 42..56`) : 2 petits pavillons de décor (`12 × 9 m`) avec une ruelle étroite (`3 m`) entre eux pour la poursuite du chien (`Q05`).
   - **Bande 2 · Placette & Garage (`x = 52..74`)** :
     - Placette ouverte (`y = 26..44`) avec banc (`G01`).
     - **Garage** au sud (`x = 56, y = 50, w = 8, h = 6`) — **taille max `9 × 7 m`** — avec **escalier extérieur `link: "A1"`** (`w = 1.6, h = 4.0`, `to_floor: 1`) collé contre son mur est.
     - Voiture garée (`2 × 4.5 m`, `rot: 12`) le long du chemin vers le terrain vague (`G03`).
   - **Bande 3 · Terrain vague & Entrepôt (`x = 76..120`)** :
     - **Terrain vague vide et dégagé** (`x = 78..116, y = 18..56`) avec 2 cages de foot (`blocks`, `3.5 × 1.2 m`) (`T01`, `T02`) et l'épicentre de la Faille au centre (`T03`).
     - **Entrepôt en ruine visitable** au sud (`x = 82..106, y = 64..82`, soit `24 × 18 m`) : construit en **murs fins `0.6 m`** avec **une grande sortie de `4 m` sur son mur nord** donnant sur le terrain vague (`E03`), 4 piliers intérieurs (`1 × 1 m`) + 2 gravats inclinés (`rot: 25`, `rot: -30`) et la bombe gelée au fond (`E02`).
   - **Bande 4 · Maison d'Elias & Portail final (`x = 122..154`)** :
     - **Maison d'Elias visitable** (`x = 126..140, y = 26..37`, soit `14 × 11 m`) en **murs fins `0.6 m`**, avec :
       - **1 porte ouest (`2 m`)** face au terrain vague = Porche (`M01`),
       - **1 porte est (`2 m`)** à l'arrière vers le jardin / portail,
       - **1 cloison interne** séparant le salon (`M02`, table `2.2 × 1.2 m`) et la cage d'escalier,
       - **Escalier intérieur `link: "A2"`** (`w = 1.6, h = 4.0`, `to_floor: 1`).
     - **Portail lumineux final (`F01`)** dans la clairière/jardin à l'est derrière la maison d'Elias (`x = 148, y = 32`).

3. **PARCOURS (`path`) STRICT — ZÉRO COLLISION, ZÉRO BOUCLE** :
   - Sur `level: 0`, le `path` est une **chaîne simple qui avance d'Ouest en Est** :
     `Q01 (départ) → Q02 → Q03 → Q04 → Q05 → G01 → pied escalier A1 → G03 → T01 → T03 → entrée E03 → E02 → sortie E03 → M01 (porche) → M02 (salon) → pied escalier A2 → sortie est Elias → F01 (Portail final)`.
   - **INTERDIT** de revenir vers `Q01` à la fin.
   - **INTERDIT** qu'un segment traverse une `masse` pleine (passe uniquement dans les rues vides et par les portes ouvertes).
   - Sur `level: 1`, le `path` reste **uniquement à l'intérieur de la maison d'Elias** (`A2 → M03`). **Ne tire JAMAIS une ligne entre le toit du garage (`A1`) et la maison d'Elias (`A2`).**

4. **MULTI-ÉTAGES (`level: 1`, `elevation_m: 3.8`)** :
   - Exactement **2 `decks`** :
     1. Toit plat du garage (`x = 56, y = 50, w = 8, h = 6`) + parapets fins (`0.4 m`) + arrivée escalier `link: "A1"` (`to_floor: 0`) aux **mêmes `(x, y)`** que l'escalier `A1` du RDC + point `G02` (observer les étoiles).
     2. Étage maison d'Elias (`x = 126, y = 26, w = 14, h = 11`) + 4 murs fins (`0.6 m`) + 1 cloison interne + arrivée escalier `link: "A2"` (`to_floor: 0`) aux **mêmes `(x, y)`** que `A2` du RDC + matelas (`1.6 × 2.2 m`) + lit + point `M03` (chambre de Nathan & croquis de l'Île).

5. **DENSITÉ & LISIBILITÉ** :
   - Espace les `points` d'au moins **`4 m`** entre eux (aucun tag empilé).
   - Au moins **`14` `blocks`** au total (dont ≥ 3 avec `rot` ≠ 0) et **`6` à `10` points `detail`** (arbres, bancs, poubelle, voiture).

---

## 2. FORMAT JSON EXACT À RENDRE (EXEMPLE DE STRUCTURE)

```json
{
  "title": "Novastar · Épisode 1 — Terre",
  "width_m": 160,
  "height_m": 100,
  "floors": [
    {
      "level": 0,
      "name": "Rez-de-chaussée (Quartier, Terrain vague & Elias)",
      "elevation_m": 0,
      "masses": [
        { "x": 10, "y": 16, "w": 14, "h": 10, "h_m": 9, "name": "Immeuble du héros (décor plein)" },
        { "x": 126, "y": 26, "w": 14, "h": 0.6, "h_m": 3.5, "name": "Mur nord maison Elias (creux)" },
        { "x": 126, "y": 36.4, "w": 14, "h": 0.6, "h_m": 3.5, "name": "Mur sud maison Elias (creux)" },
        { "x": 126, "y": 26.6, "w": 0.6, "h": 3.5, "h_m": 3.5, "name": "Mur ouest Elias haut (porte 2m dessous)" },
        { "x": 126, "y": 32.1, "w": 0.6, "h": 4.3, "h_m": 3.5, "name": "Mur ouest Elias bas" }
      ],
      "blocks": [
        { "x": 64.2, "y": 51, "w": 1.6, "h": 4.0, "rot": 0, "kind": "stairs", "to_floor": 1, "link": "A1", "note": "Escalier extérieur → Toit garage" },
        { "x": 70, "y": 40, "w": 2.0, "h": 4.5, "rot": 15, "kind": "prop", "tag": "G03", "note": "Voiture garée — vitre givrée (1.9)" }
      ],
      "path": [
        [17, 29], [17, 36], [42, 36], [60, 36], [65, 53], [72, 42], [94, 36], [94, 62], [94, 77], [94, 62], [124, 31], [133, 31], [148, 32]
      ],
      "points": [
        { "x": 17, "y": 29, "type": "beat", "tag": "Q01", "label": "Départ 1.3 · Cour immeuble du héros" },
        { "x": 148, "y": 32, "type": "beat", "tag": "F01", "label": "Portail lumineux final vers l'Académie (1.11)" }
      ]
    },
    {
      "level": 1,
      "name": "Étage +1 (Toit garage & Chambre Nathan)",
      "elevation_m": 3.8,
      "decks": [
        { "x": 56, "y": 50, "w": 8, "h": 6, "name": "Toit plat du garage" },
        { "x": 126, "y": 26, "w": 14, "h": 11, "name": "Étage maison d'Elias" }
      ],
      "masses": [
        { "x": 56, "y": 50, "w": 8, "h": 0.4, "h_m": 1, "name": "Parapet nord toit garage" }
      ],
      "blocks": [
        { "x": 64.2, "y": 51, "w": 1.6, "h": 4.0, "rot": 0, "kind": "stairs", "to_floor": 0, "link": "A1", "note": "Arrivée escalier ← RDC" },
        { "x": 136, "y": 28, "w": 1.6, "h": 4.0, "rot": 0, "kind": "stairs", "to_floor": 0, "link": "A2", "note": "Palier escalier ← Salon RDC" }
      ],
      "path": [
        [136.8, 30], [130, 31]
      ],
      "points": [
        { "x": 60, "y": 53, "type": "beat", "tag": "G02", "label": "Toit du garage · observer les étoiles (1.5)" },
        { "x": 130, "y": 31, "type": "beat", "tag": "M03", "label": "Chambre de Nathan · croquis de l'Île (1.8)" }
      ]
    }
  ]
}
```

Valeurs autorisées : `blocks[].kind` ∈ `"cover" | "stairs" | "ladder" | "drop" | "prop" | "fence"` · `points[].type` ∈ `"beat" | "detail"`.
Rends **UNIQUEMENT le JSON complet** (respecte toutes les zones `Q01–Q05`, `G01–G03`, `T01–T03`, `E01–E03`, `M01–M03`, `F01`).

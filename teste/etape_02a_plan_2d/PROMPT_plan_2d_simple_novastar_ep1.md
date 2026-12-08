# Prompt · Plan 2D de Level Design Multi-Étages (Style Blockout Simple) — Novastar · Épisode 1 (Terre)

Tu es un **Level Designer** qui conçoit un **plan 2D vu du dessus ultra-simple, multi-étages et lisible** (style blockout Naughty Dog / Unreal) pour qu'un humain et une IA comprennent toute la map en 5 secondes.

**Aucune contrainte technique moteur ici** (pas de grille 512 uu, pas de budget mémoire, pas de chemins d'assets). Uniquement du **vrai level design en mètres réels (`1 = 1 m`)**.

---

## 1. Principe visuel (espace négatif + étages superposés)

La map est un **seul JSON** découpé en **étages (`floors[]`)** partageant exactement le **même repère `(x, y)`** (`160 m × 100 m`, `y = 0` en haut = Nord) :

- **Étage `level: 0` (Rez-de-chaussée, `elevation_m: 0`)** :
  - **Fond vide = espace marchable** (rues, cours, terrain vague, pièces ouvertes).
  - **`masses` (blocs gris)** = bâtiments, pâtés d'immeubles et murs qui sculptent les rues et les pièces par espace négatif. **Ne ferme PAS les bords du canvas avec 4 grands murs droits** : dessine une silhouette organique qui laisse l'extérieur vide autour.
- **Étages supérieurs (`level: 1`, `elevation_m: 3.8`, etc.) ou sous-sol (`level: -1`)** :
  - Contiennent **uniquement ce qui existe à cet étage**.
  - **`decks` (zones marchables en hauteur)** : obligatoire sur tout étage `!= 0` pour montrer clairement où le joueur peut marcher (ex. toit du garage, étage de la maison d'Elias, passerelle d'entrepôt), le reste étant du vide au-dessus du rez-de-chaussée.
  - Des `masses` (murs de l'étage / parapets), `blocks`, `path` et `points` posés **sur ces `decks`**.
- **Accès entre étages (`stairs` / `ladder` / `drop`)** :
  - Sur chaque accès menant à un autre étage, indique **`"to_floor": 1`** (ou `0`) et un **`"link": "A1"`** identique sur les deux étages, **aux mêmes coordonnées `(x, y)`** (à ±2 m près pour le haut/bas de l'escalier) afin que l'alignement vertical soit exact.
- **Autres éléments** :
  - **`blocks` (petits volumes sable)** : couverts, escaliers, échelles, voiture, cages de foot, piliers, meubles, murets, gravats — à vraie échelle humaine, avec `rot` (degrés) pour casser la rigidité.
  - **`path` (ligne rouge)** : Golden Path de cet étage dans l'ordre chronologique. **Ne traverse JAMAIS une `masse` grise** (passe par les espaces vides et les portes).
  - **`points`** : `"beat"` (bleu, moment clé / scène) ou `"detail"` (vert, arbre, PNJ, petit prop) + **`tag` court** (3 caractères max, ex. `Q01`, `G02`, `M03`).

---

## 2. Échelle humaine & cohérence spatiale (`1 = 1 m`)

- **Coordonnées** : pour `decks`, `masses`, `blocks`, `(x, y)` = **coin haut-gauche**, `w` = largeur (`+X`), `h` = hauteur (`+Y`). Aucun `block` ni `point` caché sous une `masse` grise.
- **Proportions réalistes** :
  - Rue de quartier : `6–8 m` · Ruelle étroite : `2,5–3,5 m`
  - Mur visitable : `0,5–1,2 m` · Porte de maison : `1,6–2 m` · Sortie d'entrepôt : `3–4 m`
  - Maison d'Elias : ~`14 × 10 m` (RdC : porche + salle à manger ; Étage +1 : chambre de Nathan accessible par escalier `A2`)
  - Voiture garée : `2 × 4,5 m` · Table / Matelas : `1,6 × 2,4 m` · Banc : `2 × 0,9 m`
  - Cage de foot improvisée : `3,5–4 m` · Terrain vague : ~`30 × 24 m` · Entrepôt : ~`24 × 16 m` (piliers `1 × 1 m`)
- **Densité cible** : `2` étages (`level: 0` et `level: 1`), `20–35` `masses`, `14–22` `blocks` (dont ≥ 3 avec `rot` ≠ 0), `10–15` points `beat`, `6–12` points `detail`, `14–20` `tag` uniques max.

---

## 3. Le scénario à mettre en scène — Novastar · Épisode 1 (Terre, Scènes 1.3 à 1.11)

Le joueur incarne un **enfant orphelin (7–8 ans, puis 12–13 ans)** dans un quartier populaire terrestre, qui devient ami avec **Nathan** (fils d'Elias et Hélène). Mets en scène ces **4 pôles interconnectés** avec un vrai rythme (compression dans les rues → ouverture sur le terrain vague) :

1. **Pôle `Q` — Immeuble du héros & Rue commerçante (Scènes 1.3, 1.5, 1.11)**
   - Cour au pied de l'immeuble du héros (`Q01` : départ 1.3, qui deviendra la zone condamnée en ruines + portail final vers l'Académie en 1.11).
   - Rue commerçante où personne ne lui répond : épicerie (`Q02`), poubelle avec un morceau de pain (`Q03`), boulangerie dont le rideau baisse (`Q04`), puis ruelle étroite où un chien poursuit les garçons (`Q05`).
2. **Pôle `G` — Placette, Garage (RdC + Toit Étage +1) & Chemin commun (Scènes 1.5, 1.9)**
   - Placette avec le banc où Nathan partage son sandwich (`G01`).
   - Garage au RdC avec **escalier/rampe `link: "A1"`** menant à l'**Étage +1 (`decks`)** : le **toit belvédère** pour observer les étoiles la nuit (`G02`).
   - Chemin commun longeant le terrain vague avec la **voiture garée** dont la vitre givre à 30°C (`G03`).
3. **Pôle `T` & `E` — Terrain vague & Entrepôt en ruine (Scènes 1.4, 1.6, 1.10)**
   - **Terrain vague dégagé** : deux cages de foot improvisées (`T01`, `T02`) pour le match fondateur (« le crochet »), puis épicentre de la **Faille** et du givre ralentissant (`T03`).
   - **Entrepôt en ruine collé au terrain vague** (`E01`) : nef visitable avec piliers et gravats en biais pour la **fuite chronométrée** depuis l'activation de la bombe gelée au fond (`E02`) jusqu'à l'**unique sortie** sur le terrain vague (`E03`). *(Optionnel : une courte passerelle haute accessible en Étage +1 si pertinent.)*
4. **Pôle `M` — Maison d'Elias & Hélène (RdC + Étage +1, Scènes 1.6, 1.7, 1.8, 1.10)**
   - **Porche visible en ligne de vue directe depuis le terrain vague** (`M01`) : refuge où Hélène pousse les garçons avant de disparaître dans la fissure (1.10).
   - **RdC** : salon / salle à manger du repas « Y'a du pain » (`M02`), bureau/mallette d'Elias, jardin arboré, et **escalier intérieur `link: "A2"`** vers l'étage.
   - **Étage +1 (`decks`)** : chambre de Nathan avec le matelas par terre et le mur du croquis de l'Île aux Trois Paliers (`M03`), fenêtre donnant sur le terrain vague.

---

## 4. Format de sortie JSON (obligatoire)

Rends **UNIQUEMENT un objet JSON valide** (sans texte ni commentaire avant ou après) suivant exactement ce format :

```json
{
  "title": "Novastar · Épisode 1 — Terre",
  "width_m": 160,
  "height_m": 100,
  "floors": [
    {
      "level": 0,
      "name": "Rez-de-chaussée (Quartier & Terrain vague)",
      "elevation_m": 0,
      "masses": [
        { "x": 8, "y": 14, "w": 16, "h": 12, "h_m": 10, "name": "Immeuble du héros" }
      ],
      "blocks": [
        { "x": 58, "y": 62, "w": 2.2, "h": 8.0, "rot": -25, "kind": "stairs", "to_floor": 1, "link": "A1", "note": "Escalier → Toit du garage (1.5)" }
      ],
      "path": [
        [21, 29], [35, 23], [53, 38]
      ],
      "points": [
        { "x": 21, "y": 29, "type": "beat", "tag": "Q01", "label": "Spawn 1.3 · Immeuble du héros / Ruines 1.11" },
        { "x": 43, "y": 21, "type": "detail", "tag": "Q03", "label": "Poubelle — morceau de pain (1.3)" }
      ]
    },
    {
      "level": 1,
      "name": "Étage +1 (Toit garage & Chambre Nathan)",
      "elevation_m": 3.8,
      "decks": [
        { "x": 44, "y": 66, "w": 15, "h": 12, "name": "Toit plat du garage" }
      ],
      "masses": [
        { "x": 44, "y": 66, "w": 15, "h": 0.5, "h_m": 1, "name": "Parapet nord du toit" }
      ],
      "blocks": [
        { "x": 57, "y": 66, "w": 2.2, "h": 2.6, "rot": -25, "kind": "stairs", "to_floor": 0, "link": "A1", "note": "Arrivée escalier ← RDC" }
      ],
      "path": [
        [58, 67], [51, 71]
      ],
      "points": [
        { "x": 51, "y": 71, "type": "beat", "tag": "G02", "label": "Toit du garage — observer les étoiles (1.5)" }
      ]
    }
  ]
}
```

Valeurs autorisées : `blocks[].kind` ∈ `"cover" | "stairs" | "ladder" | "drop" | "prop" | "fence"` · `points[].type` ∈ `"beat" | "detail"`.

# Prompt autonome · Plan 2D Grayboxing en 4 couches + Coupe — Novastar · Épisode 1 (Terre)

Tu joues le rôle d'un **Level Designer UEFN (Fortnite Creative)** en Phase 2A.
Tu dois concevoir le **plan 2D complet de grayboxing** (en 4 couches + vue en coupe) de toute la map de l'**Épisode 1 — Terre** du jeu narratif *Novastar*, prêt à être vérifié automatiquement par code puis posé en graybox dans UEFN.

---

## 1. Le scénario à traduire en level design (Épisode 1 — Terre, Scènes 1.3 à 1.11)

Le joueur incarne un **enfant orphelin (7–8 ans, puis 12–13 ans)** vivant seul dans un quartier populaire terrestre, avant de se lier d'amitié avec **Nathan** (le fils d'Elias, agent secret déguisé en « ingénieur », et d'Hélène).

Voici les séquences jouables qui doivent **toutes exister de façon cohérente sur une seule map interconnectée** :

1. **Scène 1.3 — L'enfant que personne ne voit (le quartier, 7 ans)**
   - Le joueur prend le contrôle dans son quartier. Un commerçant le chasse, des enfants vident son sac, un adulte lui bloque une entrée.
   - Dans une poubelle, il récupère un morceau de pain.
   - *Gameplay* : aucun PNJ ne répond quand le joueur essaie de parler (l'absence de dialogue et les seuils fermés créent le sentiment d'invisibilité et poussent naturellement vers le terrain vague).
2. **Scène 1.4 — Le match (le terrain vague, après-midi d'été)**
   - Terrain de foot improvisé sur le terrain vague. Nathan le choisit en dernier ; le héros brille au dribble. C'est leur rencontre fondatrice.
   - *Gameplay* : mini-jeu de foot (apprentissage du dribble « le crochet ») dans un espace dégagé et lisible.
3. **Scène 1.5 — Le chemin commun (le quartier, montage d'amitié)**
   - Ruelle (course poursuivis par un chien), boulangerie (la boulangère baisse son rideau quand le héros approche ; Nathan achète deux pains), banc/trottoir (partage de sandwich), et **toit d'un garage** la nuit pour regarder les étoiles ensemble.
   - *Gameplay / espace* : parcours urbain varié + accès en hauteur au toit du garage surplombant le quartier.
4. **Scène 1.6 — La bombe (maison d'Elias → entrepôt en ruine, canicule)**
   - Nathan vole une petite sphère (bombe gelée) dans la mallette de son père chez Elias, puis ils vont jouer avec dans un **entrepôt en ruine qui borde le terrain vague**.
   - La sphère s'active : flash de gel instantané, puis avec la canicule la glace fond vite et le bâtiment s'effondre.
   - *Gameplay* : **fuite chronométrée** à travers l'entrepôt (sol qui fond, obstacles/piliers, plafond qui tombe, sortie lisible vers le terrain vague).
5. **Scènes 1.7 & 1.8 — « Y'a du pain » & La légende (maison d'Elias & Hélène)**
   - Juste après la fuite, Elias les recueille sans crier et Hélène nourrit le héros (« Entre. Y'a du pain »). Le soir, le héros dort sur un matelas par terre chez Nathan ; Elias raconte la légende de l'*Île aux Trois Paliers* et les garçons la dessinent.
   - *Gameplay* : zone refuge calme, chaleureuse et identifiable visuellement depuis l'extérieur.
6. **Scènes 1.9 & 1.10 — Cinq ans plus tard & La faille (12–13 ans, soir doré → chaos)**
   - En longeant le chemin commun **devant le terrain vague de l'ancien entrepôt**, le ciel se déchire au-dessus du terrain vague. Le héros touche la vitre d'une voiture garée : du givre se forme en plein été (« Il fait trente degrés… »).
   - Hélène accourt et pousse les garçons sous un **porche**, puis une fissure s'ouvre entre eux et elle disparaît dans la lumière et le givre. Elias arrive en armure et scelle la faille.
   - *Gameplay* : **survie et fuite** depuis le terrain vague vers le porche refuge (fissures qui avancent, zones de givre qui ralentissent le joueur).
7. **Scène 1.11 — « Je viens avec vous » (lendemain, zone condamnée)**
   - Le héros est assis sur les **ruines de son immeuble** dans la zone condamnée. Elias et Nathan viennent le chercher ; ils traversent un **portail** vers l'Académie (Épisode 2).
   - *Cohérence spatiale* : l'immeuble du héros de la Scène 1.3 et la zone condamnée de la Scène 1.11 sont le même lieu (boucle spatiale de début et fin d'épisode).

---

## 2. Règles géométriques strictes UEFN (vérifiées par code)

- **Grille** : `tile_size_uu = 512.0` (5,12 m/tuile), `floor_height_uu = 384.0` (3,84 m/étage), `origin_uu = [0.0, 0.0, 0.0]`.
- **Dimensions de la map** : `tiles_x = 24`, `tiles_y = 24` (coordonnées tuiles strictement dans `[0, 24]` pour `a_scene`, `c_details`, `d_effets`).
- **Conversion en boîte englobante 3D (AABB en uu)** :
  - `min_x = tile_x * 512`, `max_x = (tile_x + size_tiles_x) * 512`
  - `min_y = tile_y * 512`, `max_y = (tile_y + size_tiles_y) * 512`
  - Si `kind == "surface"` : la dalle s'épaissit vers le **BAS** d'au moins `256 uu` :
    - `max_z = floor_z * 384`
    - `min_z = max_z - max(height_floors * 384, 256)`
  - Pour tout autre `kind` (`structure`, `cover`, `ramp`, `spawn`, `device`, `backdrop`, `prop`, `light`, `vfx`, `audio_zone`) : l'objet s'épaissit vers le **HAUT** d'au moins `64 uu` :
    - `min_z = floor_z * 384`
    - `max_z = min_z + max(height_floors * 384, 64)`
- **Zéro chevauchement 3D** (`tolérance 10 uu`) entre tous les objets solides (`a_scene`, `b_fonds`, `c_details`) :
  - **PIÈGE N°1** : deux `surface` à des hauteurs proches (ex. `floor_z = 0` et `floor_z = 0.25`) qui se superposent en X/Y **se chevauchent en Z** car elles s'épaississent de `256 uu` vers le bas ! Toutes tes `surface` doivent donc être **strictement adjacentes en X/Y (jamais superposées)**, comme un pavage propre.
  - **PIÈGE N°2** : deux objets posés sur la même surface ne doivent jamais se recouper en X/Y.
- **Zéro objet flottant** :
  - Chaque objet solide doit toucher le sol (`floor_z = 0`) ou reposer exactement sur la face supérieure d'une surface (`floor_z` égal au `floor_z` de la surface qui est sous son empreinte X/Y).
  - Les effets non solides (`light`, `vfx`, `audio_zone` dans `d_effets`) doivent impérativement avoir `"floating_exempt": true`.
- **Accessibilité (parcours en largeur vérifié)** :
  - Toutes les `surface` jouables doivent être joignables depuis le spawn : écart horizontal `<= 200 uu` et dénivelé `<= 120 uu` (soit `0.25` étage = `96 uu`), **ou** reliées par une `ramp` qui touche les deux surfaces (une `ramp` se pose sur la surface basse avec `floor_z` = surface basse, `height_floors` = différence d'étages, et colle au bord de la surface haute).
- **Qualité de level design** :
  - Largeurs de circulation jouables `>= 1` tuile (`512 uu`, minimum absolu `180 uu`).
  - Lignes de vue (*sightlines*) lisibles entre les lieux majeurs (notamment terrain vague ↔ entrepôt ↔ porche d'Elias).
  - **100 % des objets** portent une `reason` de level designer (>= 10 caractères expliquant son rôle spatial ou narratif) et une `pass` (`"reel"`, `"jouable"` ou `"admirable"`).
- **Budget mémoire total** : somme des `estimated_memory_kb` `<= 3200` Ko.

---

## 3. Contenu obligatoire des 4 couches & conventions `asset_ref`

1. **`a_scene`** (volumes jouables & architecture graybox) :
   - Au moins **1 `spawn`** (Scène 1.3), des **`surface`** couvrant les 5 zones du quartier (avec au moins 2 niveaux de hauteur, dont le toit du garage relié par une **`ramp`**), les **`structure`** / **`cover`** de chaque lieu (immeuble du héros, commerces/boulangerie/ruelle, cages de foot + voiture givrée, façade & piliers de l'entrepôt, porche d'Hélène + maison d'Elias), et les **`device`** déclencheurs clés (invisibilité 1.3, match/faille 1.4 & 1.10, bombe gelée 1.6, chambre/croquis 1.8, belvédère étoiles 1.5, portail final 1.11).
2. **`b_fonds`** : au moins **4 `backdrop`** fermant l'horizon sur les bords de la map (sans chevaucher les `surface`).
3. **`c_details`** : au moins **4 `prop`** narratifs (poubelle du pain 1.3, banc du sandwich 1.5, gravats entrepôt 1.6, barrières zone condamnée 1.11, table du repas 1.7…).
4. **`d_effets`** : au moins **2 `light`** et **1 `audio_zone`** avec `"floating_exempt": true`.
5. **`section_view`** : une vue en coupe cohérente avec les hauteurs posées (`axis`: `"X"` ou `"Y"`, `slice_tile`, `elevations`).

**Conventions `asset_ref` (pour le pipeline UEFN 44.00)** :
- Volumes graybox : `"GRAYBOX:CUBE"` ou `"GRAYBOX:RAMP"`
- Appareils UEFN : `"DEVICE:PlayerSpawner"`, `"DEVICE:CaptureArea"`, `"DEVICE:CustomizableLight"`, `"DEVICE:AudioPlayer"`
- Props catalogue : `"ASSET:/Fortnite/Props/<NomProp>"`

---

## 4. Format JSON obligatoire (exemple minimal de syntaxe)

Rends **UNIQUEMENT un objet JSON valide** (sans texte ni commentaire avant ou après) respectant exactement cette structure :

```json
{
  "district_id": "ep1_terre",
  "name": "Novastar · Épisode 1 — Terre",
  "role": "Description courte du rôle spatial de la map",
  "grid": {
    "tile_size_uu": 512.0,
    "floor_height_uu": 384.0,
    "tiles_x": 24,
    "tiles_y": 24,
    "origin_uu": [0.0, 0.0, 0.0]
  },
  "memory_budget_kb": 3200,
  "connectors": [
    {
      "id": "PORTAIL_VERS_EP2_CADETS",
      "target_district": "ep2_academie_cadets",
      "tile_x": 4.0,
      "tile_y": 14.0,
      "width_tiles": 2.0
    }
  ],
  "layers": {
    "a_scene": [
      {
        "id": "EXEMPLE_SOL",
        "label": "Dalle exemple",
        "kind": "surface",
        "pass": "reel",
        "reason": "Exemple de surface à z=0 s'épaississant vers le bas.",
        "tile_x": 2.0,
        "tile_y": 2.0,
        "floor_z": 0.0,
        "size_tiles_x": 6.0,
        "size_tiles_y": 6.0,
        "height_floors": 0.67,
        "yaw_deg": 0.0,
        "asset_ref": "GRAYBOX:CUBE",
        "estimated_memory_kb": 20,
        "floating_exempt": false
      },
      {
        "id": "EXEMPLE_RAMPE",
        "label": "Rampe exemple",
        "kind": "ramp",
        "pass": "jouable",
        "reason": "Exemple de rampe posée sur la dalle basse (z=0) et collée à une dalle à z=0.25.",
        "tile_x": 7.0,
        "tile_y": 4.0,
        "floor_z": 0.0,
        "size_tiles_x": 1.0,
        "size_tiles_y": 2.0,
        "height_floors": 0.25,
        "yaw_deg": 0.0,
        "asset_ref": "GRAYBOX:RAMP",
        "estimated_memory_kb": 14,
        "floating_exempt": false
      }
    ],
    "b_fonds": [],
    "c_details": [],
    "d_effets": []
  },
  "section_view": {
    "axis": "X",
    "slice_tile": 12.0,
    "elevations": [
      {
        "label": "Sol bas (0F)",
        "start_tile": 2.0,
        "end_tile": 16.0,
        "floor_z": 0.0,
        "height_floors": 0.1
      }
    ]
  },
  "overlap_exceptions": []
}
```

Valeurs autorisées pour `kind` : `"surface"`, `"structure"`, `"cover"`, `"ramp"`, `"spawn"`, `"device"`, `"backdrop"`, `"prop"`, `"light"`, `"vfx"`, `"audio_zone"`.
Valeurs autorisées pour `pass` : `"reel"`, `"jouable"`, `"admirable"`.

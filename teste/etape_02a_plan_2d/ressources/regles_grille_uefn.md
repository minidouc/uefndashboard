# Règles géométriques strictes de la grille UEFN

- **Taille d'une tuile :** `tile_size_uu = 512.0` (5,12 m)
- **Hauteur d'un étage :** `floor_height_uu = 384.0` (3,84 m)
- **Origine du quartier :** `[0.0, 0.0, 0.0]`
- **Dimensions du quartier :** `tiles_x = 16`, `tiles_y = 16` (coordonnées tuiles entre `0` et `16`).

## Conversion en boîtes englobantes (AABB en uu)
Pour chaque objet `(tile_x, tile_y, floor_z, size_tiles_x, size_tiles_y, height_floors)` :
- `min_x = tile_x * 512`, `max_x = (tile_x + size_tiles_x) * 512`
- `min_y = tile_y * 512`, `max_y = (tile_y + size_tiles_y) * 512`
- Si `kind == "surface"` :
  - La dalle s'épaissit vers le **BAS** d'au moins `256 uu` :
  - `max_z = floor_z * 384`
  - `min_z = max_z - max(height_floors * 384, 256)`
- Pour tout autre `kind` (`structure`, `cover`, `ramp`, `spawn`, `device`, `backdrop`, `prop`) :
  - L'objet s'épaissit vers le **HAUT** d'au moins `64 uu` :
  - `min_z = floor_z * 384`
  - `max_z = min_z + max(height_floors * 384, 64)`

## Pièges courants à éviter absolument
1. **Superposition de deux surfaces en X/Y :** une surface haute (`floor_z = 0.25`, soit `z in [-160, +96]`) posée au-dessus d'une surface basse (`floor_z = 0`, soit `z in [-256, 0]`) **se chevauche en Z** (`[-160, 0]`). Il faut les rendre **adjacentes** en X ou Y (ex. dalle principale `y in [2, 14]`, terrasse nord `y in [0, 2]`).
2. **Marche trop haute :** `0.25` étage = `96 uu` (accessible sans rampe car `<= 120 uu`). Au-delà (`>= 0.5` étage = `192 uu`), une `ramp` qui touche les deux surfaces est obligatoire.
3. **Objet flottant :** un objet posé sur la terrasse à `floor_z = 0.25` doit avoir `floor_z = 0.25` (pas `0.5` !).
4. **Effets non solides :** les `light`, `vfx` et `audio_zone` doivent porter `"floating_exempt": true`.

# Protocole de synchronisation — Agent PC (UEFN) ↔ Agent Git (Harnais)

Ce dossier est le **pont unique** entre :
- **l'Agent PC** (connecté à ton éditeur UEFN local sur Windows), qui prouve ce qui marche réellement ;
- **l'Agent Git / Harnais Rust** (`map-creator/`), qui développe et teste le système hors ligne.

## Règle de séparation stricte
- L'Agent PC n'écrit **QUE** dans `map-creator/compat/` (`COMPAT_STATUS.md`, `fixtures/*.json`, `mcp-inventory.latest.json`).
- Le Harnais Rust **lit** ce dossier en lecture seule (ou via l'action humaine `compat.ingest_fixture` dans le Dashboard) et ne devine jamais un format de retour MCP.

## Checklist de vérification pour l'Agent PC
À exécuter sur la version actuelle d'UEFN (**44.00+**), dans l'ordre :
1. **Ping & Inventaire MCP** : capturer la liste des toolsets/outils dans `compat/mcp-inventory.latest.json` (`python map-creator/compat/sonde_mcp.py`, utilise `list_toolsets` + `describe_toolsets`).
2. **Lecture de scène (`EditorToolset.LevelToolset.GetCurrentLevel`, `EditorToolset.LevelToolset.FindActors`)** : enregistrer la réponse brute complète dans `compat/fixtures/find_actors.json`.
3. **Pose d'une primitive (`EditorToolset.LevelToolset.AddToSceneFromClass` → `EditorToolset.PrimitiveToolset.AddCube` → `EditorToolset.ActorToolset.SetLabel`)** : enregistrer la réponse brute dans `compat/fixtures/add_cube.json`, puis relire les bornes via `EditorToolset.LevelToolset.FindActors`.
4. **Pose d'un asset catalogue / appareil (`EditorToolset.LevelToolset.AddToSceneFromAsset`)** : tester sur 1 asset légal Fortnite/Sunburst ou appareil issu de `CreativeDeviceTools.CreativeDeviceSubsystem.ListDeviceAssets`, capturer `compat/fixtures/add_from_asset.json`.
5. **Persistance OFPA (`EditorToolset.LevelToolset.SaveActor` + `EditorToolset.AssetToolset.SaveAsset` + `EditorToolset.AssetToolset.IsDirty` + relecture `EditorToolset.ActorToolset.GetActorBounds`)** : enregistrer dans `compat/fixtures/save_assets.json` et `compat/fixtures/is_dirty.json`.
6. **Compilation Verse (`SolarisEditor.VerseSourceEditorSubsystem.BuildAll`, `GetProjectInfo`, `GetLastBuildDiagnostics`)** : capturer un build sain + un build avec 1 erreur dans `compat/fixtures/verse_build.json`.
7. **Import Meshy / Mesh 3D + poids mémoire (`EditorToolset.StaticMeshToolset.ImportFile`, `ValkyrieFortniteToolset.MemoryCalculationToolset`, `ValkyrieEditor.ValkyrieProjectSize`)** : importer 3 objets types, noter la mémoire mesurée et les limites de textures/LOD dans `COMPAT_STATUS.md`.
8. **Mettre à jour `compat/COMPAT_STATUS.md`** (1 ligne par capacité : `OK`, `FORMAT_CHANGED`, `BROKEN`, `UNTESTED`) puis pousser ou coller dans l'onglet **Preuves & Compatibilité** du Dashboard.

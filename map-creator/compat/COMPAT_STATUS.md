# Statut de compatibilité UEFN (Agent PC ↔ Harnais)

Version UEFN mesurée : **43.12** (`++Fortnite+Release-43.12-CL-60809112`) · Dernière sonde live (lecture + écriture prouvée) : **2026-12-01**
Inventaire MCP live : **63 toolsets / 858 outils** (`mcp-inventory.latest.json`, `mcp-repartition.json`, `mcp-repartition.md`).
> **Changements majeurs UEFN 43.12** :
> 1. `list_toolsets` renvoie du Markdown (`- Module.Toolset: desc`).
> 2. Les anciens toolsets Python `editor_toolset.toolsets.*` (`SceneTools`, `AssetTools`, `PrimitiveTools`, `StaticMeshTools`…) sont migrés en C++ (`EditorToolset.*Toolset`, `PascalCase`).
> 3. Tous les retours sont enveloppés dans `{"returnValue": ...}` (et `refPath` dans un objet `{"refPath": "..."}`).
> 4. En mode OFPA (One File Per Actor), la pose d'un acteur ne marque pas le `.umap` dirty : utiliser `LevelToolset.SaveActor` par acteur en plus de `AssetToolset.SaveAsset`.

| Capacité / Outil MCP | Statut | Preuve / Fixture | Notes terrain (UEFN 43.12) |
| --- | --- | --- | --- |
| `SceneTools.get_current_level` → `EditorToolset.LevelToolset.GetCurrentLevel` | FORMAT_CHANGED | `fixtures/get_current_level.json` | Prouvé OK ; renvoie `{"returnValue": "/.../MyProjectAgyuhy"}` |
| `SceneTools.find_actors` → `EditorToolset.LevelToolset.FindActors` | FORMAT_CHANGED | `fixtures/find_actors.json` | Prouvé OK (24 acteurs) ; renvoie `{"returnValue": [...]}` avec `actorPath`, `bounds`, `guid`, `folderPath`, `nativeClass.refPath` |
| `AssetTools.is_dirty` → `EditorToolset.AssetToolset.IsDirty` | FORMAT_CHANGED | `fixtures/is_dirty.json` | Prouvé OK (param `assetPath`), renvoie `{"returnValue": false}` |
| `DeviceToolset.ListDeviceAssets` (`ValkyrieFortniteToolset.DeviceToolset`) | OK | `fixtures/list_devices.json` | Prouvé OK (382 appareils recensés) ; module renommé `ValkyrieFortniteToolset.DeviceToolset` |
| `PrimitiveTools.add_cube` → `EditorToolset.PrimitiveToolset.AddCube` | FORMAT_CHANGED | `fixtures/add_cube.json` | Prouvé OK (cube 300×300×300 attaché sur acteur, bounds relues exactes `[-150..150, -150..150, 350..650]`, nettoyé via `RemoveFromScene`) |
| `SceneTools.add_to_scene_from_class` → `EditorToolset.LevelToolset.AddToSceneFromClass` | FORMAT_CHANGED | `fixtures/add_cube.json` | Prouvé OK (`actorType: {"refPath": "/Script/Engine.Actor"}`, renvoie `{"returnValue": {"refPath": "..."}}`) |
| `SceneTools.add_to_scene_from_asset` → `EditorToolset.LevelToolset.AddToSceneFromAsset` | FORMAT_CHANGED | `fixtures/add_from_asset.json` | Prouvé OK (`/Armory/Meshes/SM_Core_Pistol.SM_Core_Pistol` instancié en `FortStaticMeshActor`, nettoyé via `RemoveFromScene`) |
| `DeviceToolset.PlaceDevice` (`ValkyrieFortniteToolset.DeviceToolset`) | UNTESTED | `fixtures/place_device.json` | Module renommé `ValkyrieFortniteToolset.DeviceToolset` — pose d'appareil à reprouver sur 43.12 |
| `AssetTools.save_assets` → `EditorToolset.AssetToolset.SaveAsset` + `LevelToolset.SaveActor` | FORMAT_CHANGED | `fixtures/save_assets.json` | Prouvé OK : `SaveActor` persiste l'acteur OFPA (`{"returnValue": null}`) ; `SaveAsset(level)` répond `Asset has no unsaved changes` si seul un acteur OFPA a bougé |
| `SceneTools.set_actor_folder` → `EditorToolset.LevelToolset.SetActorFolder` | BROKEN | `fixtures/set_actor_folder.json` | Toujours sans effet sur 43.12 : renvoie `isError=null` mais relecture `FindActors` garde `folderPath="None"` — garder le rollback via `refPath` |
| `VerseToolset.BuildAll` (`VerseToolset.VerseToolset`) | OK | `fixtures/verse_build.json` | Prouvé OK (build sain renvoie `{"returnValue": []}`) |
| `StaticMeshTools.import_file` → `EditorToolset.StaticMeshToolset.ImportFile` | UNTESTED | `fixtures/meshy_import.json` | Migré C++ (22 outils, ajout Nanite & `QualityLevelMinLod`) — import Meshy à tester sur 43.12 |
| `Memory.island_budget_query` → `SpatialProfilerToolset.ProfilerToolset` + `InsightsToolset.MemorySnapshotToolset` + `MaterialCostToolset` | OK | `fixtures/memory_probe.json` | **Nouveaux toolsets 43.12** : `SpatialProfilerToolset.ListSources` répond en live (`state: "Ready"`, source `Publier`) ; `MemorySnapshotToolset` requiert `instanceId` ; `MaterialCostToolset` (`GetCost`/`GetGraph`) dispo |
| `Landscape.terrain_tools` / HLOD | BROKEN | — | Toujours aucun outil Landscape/Terrain ni HLOD dans les 858 outils MCP 43.12 (nouveaux : `PCGToolset` 31 outils, `GeometryTools` 6 outils) |

# Statut de compatibilité UEFN (Agent PC ↔ Harnais)

Version UEFN mesurée : **44.00** (`++Fortnite+Release-44.00-CL-61084164`) · Dernière sonde live : **2026-12-06**
Inventaire MCP live : **97 toolsets / 1 429 outils** (`mcp-inventory.latest.json`, `mcp-repartition.json`, `mcp-repartition.md`).
> **Changements majeurs UEFN 44.00 (vs 43.12)** :
> 1. Méta-outils MCP : `describe_toolset` (singulier) remplacé par **`describe_toolsets`** (pluriel, par lot avec `include_schemas: true`) + **`describe_tools`**.
> 2. Nouveaux toolsets clés : **`ValkyrieFortniteToolset.MemoryCalculationToolset`** (7 outils mémoire île), **`ValkyrieEditor.ValkyrieProjectSize`** (`FetchProjectSizeStats`, `FetchProjectLimits`), **`EntityEditor.SceneGraphEditorSubsystem`** (28 outils, remplace `EntityToolset` + `PrefabToolset`), **`PCGEditor.PCGEditorSubsystem`** (43), **`MeshPartitionEditor.MeshPartitionToolsetSubsystem`** (3), **`VerseTagsEditor.VerseTagsEditorSubsystem`** (5).
> 3. Renommages structurants : `VerseToolset.VerseToolset` → **`SolarisEditor.VerseSourceEditorSubsystem`** (14 outils, +`GetLastBuildDiagnostics`, `GetProjectInfo`) ; `ValkyrieFortniteToolset.DeviceToolset` → **`CreativeDeviceTools.CreativeDeviceSubsystem`** (8 outils, `PlaceDevice` retiré → passer par `LevelToolset.AddToSceneFromAsset`).
> 4. Conventions conservées depuis 43.12 : retours enveloppés dans `{"returnValue": ...}`, objets `{"refPath": "..."}`, et sauvegarde OFPA via `LevelToolset.SaveActor` + `AssetToolset.SaveAsset`.

| Capacité / Outil MCP | Statut | Preuve / Fixture | Notes terrain (UEFN 44.00) |
| --- | --- | --- | --- |
| `EditorToolset.LevelToolset.GetCurrentLevel` | OK | `fixtures/get_current_level.json` | Présent inchangé en 44.00 ; renvoie `{"returnValue": "/.../MyProjectAgyuhy"}` |
| `EditorToolset.LevelToolset.FindActors` | OK | `fixtures/find_actors.json` | Présent inchangé en 44.00 ; renvoie `{"returnValue": [...]}` avec `actorPath`, `bounds`, `guid`, `folderPath` |
| `EditorToolset.AssetToolset.IsDirty` | OK | `fixtures/is_dirty.json` | Présent inchangé en 44.00 (param `assetPath`), renvoie `{"returnValue": false}` |
| `CreativeDeviceTools.CreativeDeviceSubsystem.ListDeviceAssets` | FORMAT_CHANGED | `fixtures/list_devices.json` | **Renommé en 44.00** (ex-`ValkyrieFortniteToolset.DeviceToolset`) ; lecture seule OK (228 appareils) |
| `EditorToolset.PrimitiveToolset.AddCube` | OK | `fixtures/add_cube.json` | Présent inchangé en 44.00 (prouvé en 43.12 : cube 300×300×300, bounds exactes) |
| `EditorToolset.LevelToolset.AddToSceneFromClass` | OK | `fixtures/add_cube.json` | Présent inchangé en 44.00 (`actorType: {"refPath": "/Script/Engine.Actor"}`) |
| `EditorToolset.LevelToolset.AddToSceneFromAsset` | OK | `fixtures/add_from_asset.json` | Présent inchangé en 44.00 (sert aussi à poser les appareils depuis le retrait de `PlaceDevice`) |
| `DeviceToolset.PlaceDevice` | BROKEN | — | **Supprimé en 44.00** lors de la migration vers `CreativeDeviceTools.CreativeDeviceSubsystem` — utiliser `LevelToolset.AddToSceneFromAsset` |
| `EditorToolset.AssetToolset.SaveAsset` + `LevelToolset.SaveActor` | OK | `fixtures/save_assets.json` | Présents inchangés en 44.00 ; en OFPA, utiliser `SaveActor` par acteur + `SaveAsset` |
| `EditorToolset.LevelToolset.SetActorFolder` | BROKEN | `fixtures/set_actor_folder.json` | Prouvé sans effet en 43.12 (`folderPath="None"` à la relecture) — garder le rollback via `refPath` |
| `SolarisEditor.VerseSourceEditorSubsystem` (`BuildAll`, `GetLastBuildDiagnostics`, `GetProjectInfo`) | FORMAT_CHANGED | `fixtures/verse_build.json` | **Renommé en 44.00** (ex-`VerseToolset.VerseToolset`) ; lecture seule OK (`GetProjectInfo` + `GetLastBuildDiagnostics: []`) |
| `EditorToolset.StaticMeshToolset.ImportFile` | UNTESTED | `fixtures/meshy_import.json` | Présent (22 outils, Nanite & `QualityLevelMinLod`) — import Meshy à tester |
| `ValkyrieFortniteToolset.MemoryCalculationToolset` + `ValkyrieEditor.ValkyrieProjectSize` + `SpatialProfilerToolset` | OK | `fixtures/memory_probe.json` | **Nouveaux en 44.00** : `MemoryCalculationToolset` (7 outils mémoire île) + `ValkyrieProjectSize.FetchProjectLimits` (`publishingMemorySize=314572800`, `fileCount=20480`) |
| `Landscape.terrain_tools` / HLOD | BROKEN | — | Toujours aucun outil Landscape/Terrain ni HLOD dans les 1 429 outils MCP 44.00 (nouveaux : `PCGEditorSubsystem` 43, `MeshPartitionToolsetSubsystem` 3) |

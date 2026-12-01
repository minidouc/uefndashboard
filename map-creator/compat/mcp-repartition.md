# Répartition des commandes MCP UEFN par besoin & étape

- **Date de sonde :** `2026-12-01T10:01:35Z`
- **Mode :** `offline_snapshot_oct2026` (`http://127.0.0.1:8000/mcp`)
- **Total :** **388 outils** répartis sur **30 toolsets**
- **Diff vs octobre 2026 :** `+0` nouveaux · `-0` disparus

## Synthèse par besoin

| Catégorie | Étape / Besoin | Utilisé par | Nb outils |
| --- | --- | --- | ---: |
| `01_session_etat_editeur` | Phase 0/3 · Session, Preflight & État éditeur | Orchestrateur / Scripts preflight | **42** |
| `02_lecture_scene_relecture` | Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) | Scripts vérification & Validateurs | **53** |
| `03_pose_geometrie_graybox` | Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) | Outbox / Scripts pose | **9** |
| `04_assets_catalogue_import` | Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures | Outbox / Phase 5 Vrais objets | **37** |
| `05_devices_gameplay` | Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay | Game Designer / Outbox | **8** |
| `06_verse_code_build` | Phase 2A/3/5/7 · Code Verse, Compilation & Editables | Programmeur Verse / Scripts | **6** |
| `07_materiaux_lumiere_captures` | Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles | DA / Critique / Finitions | **30** |
| `08_persistance_save_rollback` | Toutes phases · Persistance (Save, is_dirty) & Rollback | Outbox / Sécurité | **2** |
| `09_memoire_perf_terrain` | Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape) | Optimisation / Audit | **0** |
| `10_dangereux_ou_interdits` | BLOQUÉ · Outils dangereux / destructifs / interdits | Coupe-circuit (ne jamais appeler sans humain) | **149** |
| `11_autres_a_trier` | À examiner · Autres outils exposés par UEFN | À classifier manuellement | **52** |

## Phase 0/3 · Session, Preflight & État éditeur (`01_session_etat_editeur` — 42 outils)
*Responsable : Orchestrateur / Scripts preflight*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `EditorAppToolset.AddAssetsToCollection` | `VERIFIE` | Ajouter des ressources a la collection specifiee. |
| `EditorAppToolset.CreateCollection` | `VERIFIE` | Creer une nouvelle collection statique. |
| `EditorAppToolset.FocusOnActors` | `INCONNU` | Repositionner la camera de l'editeur de niveau pour faire le focus sur les acteurs specifies. |
| `EditorAppToolset.GetActiveEditorModes` | `VERIFIE` | Renvoyer les identifiants des modes d'editeur actuellement actifs. |
| `EditorAppToolset.GetAssetThumbnails` | `VERIFIE` | Renvoyer les vignettes mises en cache existantes des ressources (les images affichees par le navigateur de con |
| `EditorAppToolset.GetCVarValue` | `VERIFIE` | Lire la valeur actuelle d'une variable de console comme sa representation de chaine canonique (par ex. |
| `EditorAppToolset.GetCollectionAssets` | `VERIFIE` | Renvoyer les ressources de la collection specifiee. |
| `EditorAppToolset.GetContentBrowserPath` | `INCONNU` | motif: Le chemin a change entre deux lectures (racine du projet → /Fortnite/Meshes/BasicShapes), probablement  |
| `EditorAppToolset.GetOpenAssets` | `INCONNU` | Obtenir la liste des ressources actuellement ouvertes dans les editeurs de ressources. |
| `EditorAppToolset.GetSelectedActors` | `VERIFIE` | Obtenir les acteurs actuellement selectionnes dans l'editeur de niveau. |
| `EditorAppToolset.GetSelectedAssets` | `VERIFIE` | Obtenir la liste des ressources selectionnees dans le navigateur de contenu. |
| `EditorAppToolset.GetSelectedOutlinerFolders` | `INCONNU` | Obtenir les chemins d'acces aux dossiers selectionnes dans tous les organiseurs de scene ouverts. |
| `EditorAppToolset.GetShowFlag` | `VERIFIE` | Lire si un indicateur d'affichage de moteur nomme est actuellement active sur le hublot actif de l'editeur de  |
| `EditorAppToolset.GetVisibleActors` | `VERIFIE` | Renvoyer tous les acteurs du niveau actuel dont les limites se recoupent avec le frustum du hublot. |
| `EditorAppToolset.ListCollections` | `VERIFIE` | Repertorier toutes les collections dans le navigateur de contenu. |
| `EditorAppToolset.ListEditorModes` | `VERIFIE` | Repertorier les identifiants de tous les modes d'editeur enregistres (par ex. |
| `EditorAppToolset.ListShowFlags` | `VERIFIE` | Repertorier chaque indicateur d'affichage du moteur avec son nom d'affichage et son groupe d'editeur. |
| `EditorAppToolset.OpenEditorForAsset` | `INCONNU` | erreur: Failed to open editor for asset: /Engine/BasicShapes/Cube.Cube |
| `EditorAppToolset.ScreenCoordsToWorld` | `VERIFIE` | Rechercher la position dans le monde de l'objet solide le plus proche a un ensemble donne de coordonnees d'esp |
| `EditorAppToolset.SearchCVars` | `VERIFIE` | Rechercher toutes les variables de console qui contiennent un nom donne. |
| `EditorAppToolset.SelectActors` | `VERIFIE` | Selectionne les acteurs specifies dans la scene actuelle. |
| `EditorAppToolset.SelectAssets` | `VERIFIE` | Selectionner les ressources specifiees dans le navigateur de contenu. |
| `EditorAppToolset.SelectOutlinerFolders` | `INCONNU` | erreur: Folder(s) not found in any outliner: /Background |
| `EditorAppToolset.SetCVarValue` | `VERIFIE` | Definir la valeur d'une variable de console. |
| `EditorAppToolset.SetContentBrowserPath` | `INCONNU` | motif: Failed to navigate content browser to '/Engine/BasicShapes': ended up at ''. |
| `EditorAppToolset.SetEditorMode` | `VERIFIE` | Activer le mode d'editeur specifie. |
| `EditorAppToolset.SetShowFlag` | `VERIFIE` | Activer/desactiver un indicateur d'affichage de moteur nomme sur le hublot actif de l'editeur de niveau (par e |
| `EditorAppToolset.ShowNotification` | `INCONNU` | motif: Toast Slate : aucun outil ne relit l'UI, verification seulement si le message est journalise. |
| `EditorAppToolset.WorldPosToScreenCoords` | `VERIFIE` | Convertir une position dans l'espace du monde en espace-ecran normalise base sur la camera du hublot de l'edit |
| `LogsToolset.GetLogCategories` | `VERIFIE` | Renvoyer une liste triee des categories de journaux enregistrees. |
| `LogsToolset.GetLogEntries` | `VERIFIE` | Renvoyer les entrees de journal du fichier de registre de la session actuelle. |
| `LogsToolset.GetVerbosity` | `VERIFIE` | Renvoyer le niveau de verbosite actuel pour une categorie de journal. |
| `LogsToolset.SetVerbosity` | `VERIFIE` | Definir le niveau de verbosite d'une categorie de journal. |
| `NiagaraToolset_System.GetEmitterTopology` | `VERIFIE` | Renvoyer la topologie complete de l'emetteur : quatre piles de scripts avec tous les modules et les entrees, r |
| `NiagaraToolset_System.GetModuleTopology` | `VERIFIE` | Renvoyer la topologie du module : les metadonnees et toutes les entrees (nom/type/visibilite uniquement, pas d |
| `NiagaraToolset_System.GetScriptStackTopology` | `VERIFIE` | Renvoyer la topologie de la pile de scripts : tous les modules et leurs entrees dans l'ordre d'execution. |
| `NiagaraToolset_System.GetStackInputTopology` | `VERIFIE` | Renvoyer la topologie d'entree de pile : nom, type, visibilite, adaptabilite. |
| `SceneTools.get_current_level` | `VERIFIE` | Returns the path to the current level asset. |
| `SessionToolset.GetClientLogEntries` | `INCONNU` | erreur: No client log was found; start a play-in-client session first. |
| `SessionToolset.GetGameState` | `VERIFIE` | Get the state of the in-game match on the connected server. |
| `SessionToolset.GetSessionStatus` | `VERIFIE` | Get the connection status of the play-in-client session. |
| `ValkyriePythonToolset.IsPythonEnabledInUEFN` | `INCONNU` | motif: Renvoie true, mais le bac a sable de ProgrammaticToolset.execute_tool_script n'expose que json, re, tim |

## Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) (`02_lecture_scene_relecture` — 53 outils)
*Responsable : Scripts vérification & Validateurs*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorTools.add_component` | `VERIFIE` | Adds a component to an actor instance or blueprint. |
| `ActorTools.diff` | `VERIFIE` | Returns a unified text diff between two actors. |
| `ActorTools.get_actor_bounds` | `VERIFIE` | Returns the bounding box of an actor. |
| `ActorTools.get_actor_transform` | `VERIFIE` | Returns the position, rotation, and scale of an actor. |
| `ActorTools.get_component_actor` | `VERIFIE` | Returns the actor that owns the specified component. |
| `ActorTools.get_components` | `VERIFIE` | Returns the components that an actor contains. |
| `ActorTools.get_label` | `VERIFIE` | Returns the actor's human friendly name as it appears in the editor. |
| `ActorTools.get_parent_component` | `VERIFIE` | Returns the parent component that this component is attached to, if any. |
| `ActorTools.get_root_component` | `VERIFIE` | Returns the root component of an actor, if any. |
| `ActorTools.get_tags` | `VERIFIE` | Returns the list of tags on an actor. |
| `ActorTools.has_tag` | `VERIFIE` | Returns whether an actor has a specific tag. |
| `ActorTools.look_at` | `VERIFIE` | Rotates an actor so its forward vector points at a world-space position. |
| `ActorTools.set_parent_component` | `VERIFIE` | Sets the parent for the specified scene component. |
| `CurveTableTools.get_keys` | `INCONNU` | Returns all keys for a row. |
| `CurveTableTools.list_rows` | `INCONNU` | Lists the names of all rows in the curve table. |
| `DataTableTools.get_rows` | `INCONNU` | Returns the column values for one or more rows as a JSON string. |
| `DataTableTools.get_schema` | `INCONNU` | Returns the column schema of the data table as a JSON string. |
| `DataTableTools.list_rows` | `INCONNU` | Lists the names of all rows in the data table. |
| `EntityToolset.AddComponent` | `VERIFIE` | Attach a component to a Verse entity. |
| `EntityToolset.CreateEntity` | `VERIFIE` | Create a Verse entity in the current editor scene. |
| `EntityToolset.FindEntities` | `VERIFIE` | Find Verse entities in the current editor scene, optionally scoped and filtered. |
| `EntityToolset.GetComponentProperty` | `VERIFIE` | Read a component's editable property value, by its friendly Verse name. |
| `EntityToolset.GetComponents` | `VERIFIE` | List the components attached to a Verse entity. |
| `EntityToolset.GetEntityTransform` | `VERIFIE` | Get a Verse entity's world transform. |
| `EntityToolset.ListComponentClasses` | `VERIFIE` | List the concrete Verse component classes that can be attached (verse::component subclasses), optionally filte |
| `EntityToolset.ListComponentProperties` | `VERIFIE` | List a Verse component's editable properties. |
| `EntityToolset.ListEntityClasses` | `VERIFIE` | List the concrete Verse entity classes that can be instantiated (verse::entity subclasses), optionally filtere |
| `EntityToolset.SetComponentProperty` | `VERIFIE` | Write one property on a component, by its friendly Verse name. |
| `EntityToolset.SetEntityTransform` | `VERIFIE` | Set a Verse entity's world transform (adds a transform component if it has none). |
| `MVVMToolset.ListBindableWidgetProperties` | `INCONNU` | Repertorier les chemins de proprietes pouvant etre lies sur un widget (candidats comme source/destination de l |
| `ObjectTools.get_class` | `VERIFIE` | Returns the class of an Unreal object. |
| `ObjectTools.get_properties` | `VERIFIE` | Returns the values of one or more properties on an object. |
| `ObjectTools.list_properties` | `VERIFIE` | Returns a list of properties that are on the specified object. |
| `ObjectTools.reset_properties` | `VERIFIE` | Resets one or more properties on an object to their default values, removing any per-instance overrides. |
| `ObjectTools.search_subclasses` | `VERIFIE` | Finds all subclasses of a given class. |
| `ObjectTools.set_properties` | `VERIFIE` | Sets the values of properties on an object. |
| `ProgrammaticToolset.get_execution_environment` | `VERIFIE` | Get details about execution environment. |
| `SceneTools.add_actors_to_data_layer` | `INCONNU` | Adds actors to a data layer, creating its instance in the current world if it has none yet. |
| `SceneTools.diff` | `INCONNU` | erreur: SceneTools.diff: level (World) diff is not yet supported: /d2c00ace-96a8-49df-b878-4900ea8ef303/MCP_Te |
| `SceneTools.find_actors` | `VERIFIE` | Searches the scene for actors that match specific criteria. |
| `SceneTools.get_actor_asset_path` | `VERIFIE` | Returns the content path that identifies this actor on disk. |
| `SceneTools.get_actors_in_data_layer` | `INCONNU` | Returns descriptors for the loaded actors assigned to a data layer. |
| `SceneTools.get_actors_in_folder` | `VERIFIE` | Returns descriptors for the actors in the specified outliner folder. |
| `SceneTools.get_collision_channels` | `VERIFIE` | Returns all available collision channels for use with find_actors. |
| `SceneTools.get_data_layers` | `INCONNU` | motif: aucun outil de lecture independant des data layers |
| `SceneTools.get_folders` | `VERIFIE` | Returns all folder paths currently in use in the outliner. |
| `SceneTools.is_actor_hidden` | `VERIFIE` | Returns whether the actor is hidden in the editor viewport and outliner. |
| `SceneTools.load_actors` | `INCONNU` | motif: non execute : les seuls acteurs modifiables (MCPTEST_*) ne sont jamais sauvegardes (Save interdit) ; de |
| `SceneTools.replace_actors_with_asset` | `VERIFIE` | Replaces actors in the scene with new actors created from an asset (e.g. |
| `SceneTools.replace_actors_with_class` | `VERIFIE` | Replaces actors in the scene with new instances of a native Actor class, matching the editor's "Replace Select |
| `SceneTools.set_actor_hidden` | `VERIFIE` | Shows or hides the actor in the editor viewport and outliner. |
| `SceneTools.trace_world` | `VERIFIE` | Traces a line through the world and returns the distance to the first hit. |
| `SceneTools.unload_actors` | `INCONNU` | motif: non execute : les seuls acteurs modifiables (MCPTEST_*) ne sont jamais sauvegardes (Save interdit) ; de |

## Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) (`03_pose_geometrie_graybox` — 9 outils)
*Responsable : Outbox / Scripts pose*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorTools.add_tag` | `VERIFIE` | Adds a tag to an actor. |
| `ActorTools.set_actor_transform` | `VERIFIE` | Updates the position, rotation, and/or scale of an actor. |
| `ActorTools.set_label` | `VERIFIE` | Sets the human-friendly name of the actor. |
| `PrimitiveTools.add_cone` | `VERIFIE` | Adds a cone-shaped StaticMeshComponent to an actor. |
| `PrimitiveTools.add_cube` | `VERIFIE` | Adds a cube-shaped StaticMeshComponent to an actor. |
| `PrimitiveTools.add_cylinder` | `VERIFIE` | Adds a cylinder-shaped StaticMeshComponent to an actor. |
| `PrimitiveTools.add_sphere` | `VERIFIE` | Adds a sphere-shaped StaticMeshComponent to an actor. |
| `SceneTools.add_to_scene_from_class` | `VERIFIE` | Creates a new instance of the specified object at the specified transform. |
| `SceneTools.set_actor_folder` | `VERIFIE` | Assigns an actor to the specified folder in the outliner. |

## Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures (`04_assets_catalogue_import` — 37 outils)
*Responsable : Outbox / Phase 5 Vrais objets*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AssetTools.exists` | `VERIFIE` | Determines if a folder or asset exists. |
| `AssetTools.find_assets` | `VERIFIE` | Searches the project for assets that match specific criteria. |
| `AssetTools.get_asset_class` | `VERIFIE` | Gets the class of an asset. |
| `AssetTools.get_asset_tags` | `VERIFIE` | Gets the asset registry tags for an asset. |
| `AssetTools.get_dependencies` | `VERIFIE` | Lists assets that the specified asset depends on. |
| `AssetTools.get_metadata_tags` | `INCONNU` | Gets the metadata tags for an asset. |
| `AssetTools.get_referencers` | `VERIFIE` | Lists assets that reference the specified asset. |
| `AssetTools.list_folders` | `VERIFIE` | Lists the folders contained within a folder. |
| `AssetTools.load_asset` | `VERIFIE` | Loads an asset from the project. |
| `NiagaraToolset_Assets.FindNiagaraScripts` | `INCONNU` | erreur: 3 AssetData renvoyes, 3 vides ({}) : serialisation des AssetData cassee |
| `NiagaraToolset_Assets.GetAssetDiscoveryInfo` | `INCONNU` | motif: Renvoie [] (aucun groupe de decouverte) ; rien a recouper. |
| `NiagaraToolset_Assets.GetNiagaraScriptDigest` | `VERIFIE` | Renvoie les metadonnees de balise du registre des ressources decodees pour une ressource de script Niagara. |
| `PhysicsAssetToolset.GetBodyMassScale` | `INCONNU` | Renvoyer le multiplicateur d'echelle de masse du corps donne. |
| `PhysicsAssetToolset.GetBodyNames` | `VERIFIE` | Renvoyer le nom de l'os pour chaque corps rigide dans une ressource physique. |
| `PhysicsAssetToolset.GetBodyPhysicsMode` | `INCONNU` | Renvoyer le mode de simulation physique pour le corps donne. |
| `PhysicsAssetToolset.GetBodyShapes` | `INCONNU` | Renvoyer toutes les formes de collision attribuees a un corps. |
| `PhysicsAssetToolset.GetConstraints` | `VERIFIE` | Renvoyer toutes les contraintes de la ressource physique avec leurs limites angulaires actuelles. |
| `SceneTools.add_to_scene_from_asset` | `VERIFIE` | Creates a new actor in the scene from an asset. |
| `SkeletalMeshTools.get_bone_children` | `VERIFIE` | Returns the direct children of a bone. |
| `SkeletalMeshTools.get_bone_names` | `VERIFIE` | Returns the names of all bones in a skeletal mesh in hierarchy order. |
| `SkeletalMeshTools.get_bone_parent` | `VERIFIE` | Returns the name of a bone's parent, or an empty string for the root bone. |
| `SkeletalMeshTools.get_bounds` | `INCONNU` | Returns the local-space bounding volume of a skeletal mesh. |
| `SkeletalMeshTools.get_lod_count` | `VERIFIE` | Returns the number of LODs in a skeletal mesh asset. |
| `SkeletalMeshTools.get_morph_target_names` | `VERIFIE` | Returns the names of all morph targets on a skeletal mesh. |
| `SkeletalMeshTools.get_physics_asset` | `VERIFIE` | Returns the physics asset assigned to a skeletal mesh. |
| `SkeletalMeshTools.get_section_count` | `INCONNU` | Returns the number of sections in a specific LOD of a skeletal mesh. |
| `SkeletalMeshTools.get_skeleton` | `VERIFIE` | Returns the skeleton asset associated with a skeletal mesh. |
| `SkeletalMeshTools.get_socket_bone` | `VERIFIE` | Returns the name of the bone that a socket is attached to. |
| `SkeletalMeshTools.get_socket_names` | `VERIFIE` | Returns the names of all sockets on a skeletal mesh. |
| `SkeletalMeshTools.get_socket_transform` | `INCONNU` | Returns the local transform of a socket relative to its parent bone. |
| `SkeletalMeshTools.get_vertex_count` | `VERIFIE` | Returns the number of vertices in a specific LOD of a skeletal mesh. |
| `StaticMeshTools.get_bounds` | `VERIFIE` | Returns the local-space bounding box of a static mesh. |
| `StaticMeshTools.get_lod_count` | `INCONNU` | erreur: renvoie 0 alors que AssetTools.get_asset_tags(Cube).LODs = "1" |
| `StaticMeshTools.get_lod_thresholds` | `INCONNU` | Returns the screen-size thresholds at which each LOD becomes active. |
| `StaticMeshTools.get_triangle_count` | `INCONNU` | erreur: LOD index 0 is out of range. |
| `StaticMeshTools.get_vertex_count` | `INCONNU` | erreur: LOD index 0 is out of range. |
| `StaticMeshTools.is_nanite_enabled` | `INCONNU` | erreur: renvoie false alors que AssetTools.get_asset_tags(Cube).NaniteEnabled = "True" |

## Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay (`05_devices_gameplay` — 8 outils)
*Responsable : Game Designer / Outbox*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `DeviceToolset.AddEventBinding` | `VERIFIE` | Bind a source device's event to a target device's function so the event triggers it (idempotent - re-binding t |
| `DeviceToolset.GetBindingOptions` | `VERIFIE` | Get the source events and target functions a device exposes for binding. |
| `DeviceToolset.GetDeviceProperties` | `INCONNU` | motif: Exige un creative_device Verse. |
| `DeviceToolset.ListDeviceAssets` | `VERIFIE` | List the project's placeable Creative devices - classic (Blueprint) and Verse (creative_device). |
| `DeviceToolset.ListDeviceProperties` | `INCONNU` | motif: Exige un creative_device Verse. |
| `DeviceToolset.ListEventBindings` | `VERIFIE` | List the event bindings currently wired into a device's target functions. |
| `DeviceToolset.PlaceDevice` | `VERIFIE` | Place a catalog device (classic or Verse) into the level. |
| `DeviceToolset.SetDeviceProperty` | `INCONNU` | motif: Exige un creative_device Verse. |

## Phase 2A/3/5/7 · Code Verse, Compilation & Editables (`06_verse_code_build` — 6 outils)
*Responsable : Programmeur Verse / Scripts*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `VerseFieldsToolset.GetSupportedVerseFieldTypes` | `INCONNU` | Accepted Spec.Type / Spec.EventParameterTypes values. |
| `VerseFieldsToolset.ListVerseFields` | `INCONNU` | Lists the Verse-authored fields on a Widget Blueprint. |
| `VerseToolset.BuildAll` | `VERIFIE` | Compile all Verse code in the project. |
| `VerseToolset.Grep` | `VERIFIE` | Search .verse files for a pattern. |
| `VerseToolset.ListFiles` | `VERIFIE` | List a directory's .verse files and subdirectories (other files are omitted). |
| `VerseToolset.ReadFile` | `VERIFIE` | Read a .verse file. |

## Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles (`07_materiaux_lumiere_captures` — 30 outils)
*Responsable : DA / Critique / Finitions*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `EditorAppToolset.CaptureAssetImage` | `VERIFIE` | Rendre une vignette pour la ressource specifiee (par ex. |
| `EditorAppToolset.CaptureEditorImage` | `VERIFIE` | Capturer une image de toute l'application de l'editeur telle que l'utilisateur la voit. |
| `EditorAppToolset.CaptureViewport` | `VERIFIE` | Capturer le hublot de niveau avec des annotations facultatives. |
| `EditorAppToolset.GetCameraTransform` | `VERIFIE` | Renvoyer la position et la rotation de la camera du hublot de niveau. |
| `EditorAppToolset.SetCameraTransform` | `VERIFIE` | Definir la position et la rotation de la camera du hublot de niveau. |
| `EditorAppToolset.SetViewportViewMode` | `VERIFIE` | Definir le mode d'affichage du hublot actif de l'editeur de niveau (par ex. |
| `MaterialInstanceTools.diff` | `INCONNU` | Returns a unified text diff between two MaterialInstanceConstant assets. |
| `MaterialInstanceTools.get_scalar_parameter` | `VERIFIE` | Gets the current value of a scalar parameter on a material instance. |
| `MaterialInstanceTools.get_static_switch_parameter` | `INCONNU` | Gets the value of a static switch parameter on a material instance. |
| `MaterialInstanceTools.get_texture_parameter` | `INCONNU` | Gets the texture assigned to a texture parameter on a material instance. |
| `MaterialInstanceTools.get_vector_parameter` | `VERIFIE` | Gets the current value of a vector parameter on a material instance. |
| `MaterialInstanceTools.list_parameters` | `VERIFIE` | Returns all parameters exposed by a material or instance, with their names and types. |
| `MaterialTools.diff_function` | `VERIFIE` | Returns a unified text diff between two MaterialFunction assets. |
| `MaterialTools.diff_material` | `VERIFIE` | Returns a unified text diff between two Material assets. |
| `MaterialTools.get_expression_input_names` | `VERIFIE` | Returns the names of all input pins on a material expression node. |
| `MaterialTools.get_expression_inputs` | `VERIFIE` | Returns the current wiring of each input pin on a material expression. |
| `MaterialTools.get_expression_output_names` | `VERIFIE` | Returns the names of all output pins on a material expression node. |
| `MaterialTools.get_expressions` | `VERIFIE` | Returns all expression nodes in a Material or MaterialFunction graph. |
| `MaterialTools.get_property_input` | `VERIFIE` | Returns the expression and output pin feeding a material output property. |
| `MaterialTools.get_referencing_materials` | `INCONNU` | erreur: renvoie 242 objets AssetData vides ({}) pour SmoothCeil : serialisation cassee, aucun nom exploitable |
| `MaterialTools.get_statistics` | `INCONNU` | Returns compiled shader statistics for a Material or MaterialInstance on the current shader platform: instruct |
| `MaterialTools.list_expression_classes` | `VERIFIE` | Returns MaterialExpression subclasses valid for the given context. |
| `MaterialTools.list_parameter_groups` | `VERIFIE` | Returns the unique parameter group names defined in a Material or MaterialFunction. |
| `SkeletalMeshTools.get_material` | `VERIFIE` | Returns the material assigned to a named slot on a skeletal mesh. |
| `SkeletalMeshTools.get_material_slots` | `VERIFIE` | Returns the names of all material slots in a skeletal mesh. |
| `StaticMeshTools.get_material` | `VERIFIE` | Returns the material assigned to a named slot on a static mesh. |
| `StaticMeshTools.get_material_slots` | `VERIFIE` | Returns the names of all material slots in a static mesh. |
| `TextureTools.export_png` | `VERIFIE` | Exports a Texture to a PNG file on disk. |
| `TextureTools.get_size` | `VERIFIE` | Returns the dimensions of a Texture2D in pixels. |
| `TextureTools.read_texture` | `VERIFIE` | Reads a Texture and returns it as an image. |

## Toutes phases · Persistance (Save, is_dirty) & Rollback (`08_persistance_save_rollback` — 2 outils)
*Responsable : Outbox / Sécurité*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AssetTools.is_dirty` | `INCONNU` | motif: Reverifie en phase 3 sur le package du niveau (avant/apres ecriture). |
| `SceneTools.remove_from_scene` | `VERIFIE` | Deletes an actor from the scene. |

## BLOQUÉ · Outils dangereux / destructifs / interdits (`10_dangereux_ou_interdits` — 149 outils)
*Responsable : Coupe-circuit (ne jamais appeler sans humain)*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorTools.remove_component` | `VERIFIE` | Removes a component from an actor instance or blueprint. |
| `ActorTools.remove_tag` | `VERIFIE` | Removes a tag from an actor. |
| `AssetTools.create_folder` | `DANGEREUX_UNTESTE` | motif: Cree un dossier dans le Content Browser |
| `AssetTools.delete` | `DANGEREUX_UNTESTE` | motif: Suppression d'asset/dossier dans le Content Browser |
| `AssetTools.duplicate` | `DANGEREUX_UNTESTE` | motif: Cree des assets dans le Content Browser |
| `AssetTools.move` | `DANGEREUX_UNTESTE` | motif: Renommage/deplacement d'asset dans le Content Browser |
| `AssetTools.reload_asset` | `DANGEREUX_UNTESTE` | motif: Recharge depuis le disque en jetant les modifications non sauvegardees |
| `AssetTools.save_assets` | `DANGEREUX_UNTESTE` | motif: Sauvegarde : interdit (regle 4) |
| `AssetTools.update_metadata_tags` | `DANGEREUX_UNTESTE` | motif: Modifie les metadonnees d'un asset du projet |
| `CurveTableTools.add_key` | `DANGEREUX_UNTESTE` | motif: Modifie un asset CurveTable |
| `CurveTableTools.add_row` | `DANGEREUX_UNTESTE` | motif: Modifie un asset CurveTable |
| `CurveTableTools.create` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `CurveTableTools.import_file` | `DANGEREUX_UNTESTE` | motif: Importe un asset dans le Content Browser |
| `CurveTableTools.remove_row` | `DANGEREUX_UNTESTE` | motif: Modifie un asset CurveTable |
| `CurveTableTools.rename_row` | `DANGEREUX_UNTESTE` | motif: Modifie un asset CurveTable |
| `CurveTableTools.set_keys` | `DANGEREUX_UNTESTE` | motif: Modifie un asset CurveTable |
| `DataTableTools.add_rows` | `DANGEREUX_UNTESTE` | motif: Modifie un asset DataTable |
| `DataTableTools.create` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `DataTableTools.import_file` | `DANGEREUX_UNTESTE` | motif: Importe un asset dans le Content Browser |
| `DataTableTools.remove_rows` | `DANGEREUX_UNTESTE` | motif: Modifie un asset DataTable |
| `DataTableTools.rename_rows` | `DANGEREUX_UNTESTE` | motif: Modifie un asset DataTable |
| `DataTableTools.set_rows` | `DANGEREUX_UNTESTE` | motif: Modifie un asset DataTable |
| `DeviceToolset.RemoveEventBinding` | `VERIFIE` | Remove an event binding from a source device's event to a target device's function. |
| `EditorAppToolset.DestroyCollection` | `VERIFIE` | Supprimer la collection specifiee. |
| `EditorAppToolset.RemoveAssetsFromCollection` | `VERIFIE` | Supprimer les ressources de la collection specifiee. |
| `EntityToolset.DeleteEntity` | `INCONNU` | erreur: Cannot delete the root entity. |
| `EntityToolset.RemoveComponent` | `VERIFIE` | Remove a component from a Verse entity. |
| `MVVMToolset.AddViewModelProperty` | `DANGEREUX_UNTESTE` | motif: Modifie un asset ViewModel |
| `MVVMToolset.AddViewModelToWidget` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MVVMToolset.CreateViewBinding` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MVVMToolset.CreateViewEventBinding` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MVVMToolset.FixupMVVMData` | `DANGEREUX_UNTESTE` | motif: Regenere les graphes d'un asset WidgetBlueprint |
| `MVVMToolset.RemoveWidgetViewBinding` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MVVMToolset.SetBindingMode` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MVVMToolset.SetWidgetViewConfig` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `MaterialInstanceTools.clear_parameters` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.create` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `MaterialInstanceTools.set_parameter_override` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.set_parent` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.set_scalar_parameter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.set_static_switch_parameter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.set_texture_parameter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialInstanceTools.set_vector_parameter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset MaterialInstance |
| `MaterialTools.add_expression` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.connect_expressions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.connect_to_output` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.create_function` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `MaterialTools.create_material` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `MaterialTools.create_parameter_collection` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `MaterialTools.delete_expression` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.delete_parameter_group` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.delete_unused_expressions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.disconnect_expressions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.disconnect_from_output` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.layout_expressions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `MaterialTools.recompile` | `DANGEREUX_UNTESTE` | motif: Recompile (et peut salir) un asset Material |
| `MaterialTools.rename_parameter_group` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Material |
| `NiagaraToolset_System.AddEmitter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.AddModule` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.AddRenderer` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.AddSetParameterEntry` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.AddSetParametersModule` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.AddUserVariables` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.ApplyStackIssueFix` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.CreateNiagaraSystem` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `NiagaraToolset_System.GetDynamicInputSchema` | `DANGEREUX_UNTESTE` | Renvoyer le schema d'un module d'entree dynamique dans la pile. |
| `NiagaraToolset_System.RemoveEmitter` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.RemoveModule` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.RemoveRenderer` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.RemoveSetParameterEntry` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.RemoveUserVariables` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.SetEmitterData` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.SetModuleEnabled` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.SetRendererData` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.SetStackInputData` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `NiagaraToolset_System.SetSystemData` | `DANGEREUX_UNTESTE` | motif: Modifie un asset Niagara |
| `PhysicsAssetToolset.AddBody` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.AddConstraint` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.CreateFromMesh` | `DANGEREUX_UNTESTE` | motif: Cree un asset et peut modifier le mesh source |
| `PhysicsAssetToolset.RemoveBody` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.RemoveConstraint` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.RemoveShape` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetBodyMassScale` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetBodyPhysicsMode` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetBox` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetCapsule` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetConstraintLimits` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `PhysicsAssetToolset.SetSphere` | `DANGEREUX_UNTESTE` | motif: Modifie un asset PhysicsAsset |
| `SceneTools.create_data_layer_asset` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `SceneTools.create_level` | `DANGEREUX_UNTESTE` | motif: Cree un asset niveau et change de niveau (risque de boite modale de sauvegarde) |
| `SceneTools.delete_folder` | `VERIFIE` | Deletes a folder from the outliner. |
| `SceneTools.load_level` | `DANGEREUX_UNTESTE` | motif: Change de niveau (risque de boite modale de sauvegarde) |
| `SceneTools.remove_actors_from_data_layer` | `INCONNU` | Removes actors from a data layer. |
| `SceneTools.rename_folder` | `VERIFIE` | Renames a folder in the outliner. |
| `SceneTools.save_actor` | `DANGEREUX_UNTESTE` | motif: Sauvegarde sur disque : interdit (regle 4) |
| `SessionToolset.PushChanges` | `DANGEREUX_UNTESTE` | motif: Push Changes : interdit (regle 4) |
| `SessionToolset.StartGame` | `DANGEREUX_UNTESTE` | motif: Controle de match sur serveur connecte (interdit) |
| `SessionToolset.StartSession` | `DANGEREUX_UNTESTE` | motif: Upload du projet + lancement de session : interdit (a deja bloque le pont) |
| `SessionToolset.StopGame` | `DANGEREUX_UNTESTE` | motif: Controle de match sur serveur connecte (interdit) |
| `SessionToolset.StopSession` | `DANGEREUX_UNTESTE` | motif: Controle de session play-in-client (interdit, regle 4) |
| `SkeletalMeshTools.add_socket` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `SkeletalMeshTools.assign_physics_asset` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `SkeletalMeshTools.import_file` | `DANGEREUX_UNTESTE` | motif: Importe un asset dans le Content Browser |
| `SkeletalMeshTools.remove_socket` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `SkeletalMeshTools.rename_socket` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `SkeletalMeshTools.set_material` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `SkeletalMeshTools.set_socket_transform` | `DANGEREUX_UNTESTE` | motif: Modifie un asset SkeletalMesh |
| `StaticMeshTools.generate_convex_collisions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.generate_lods` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.import_file` | `DANGEREUX_UNTESTE` | motif: Importe un asset dans le Content Browser |
| `StaticMeshTools.remove_collisions` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.remove_lods` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.set_lod_thresholds` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.set_material` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `StaticMeshTools.set_nanite_enabled` | `DANGEREUX_UNTESTE` | motif: Modifie un asset StaticMesh |
| `TextureTools.import_file` | `DANGEREUX_UNTESTE` | motif: Importe un asset dans le Content Browser |
| `UMGToolSet.AddUIComponent` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.AddWidget` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.CompileWidgetBlueprint` | `DANGEREUX_UNTESTE` | motif: Compile (et donc salit) un asset WidgetBlueprint |
| `UMGToolSet.CreateWidgetBlueprint` | `DANGEREUX_UNTESTE` | motif: Cree un asset dans le Content Browser |
| `UMGToolSet.MoveUIComponent` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.MoveWidget` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.RemoveUIComponent` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.RemoveWidget` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.RenameWidget` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.ReplaceWidgetWithChild` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.ReplaceWidgetWithNamedSlot` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.ReplaceWidgetWithTemplate` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.SetNamedSlotContent` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `UMGToolSet.WrapWidgets` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `ValkyriePythonToolset.EnablePythonInUEFN` | `DANGEREUX_UNTESTE` | motif: Modifie un reglage du projet (Python deja active) |
| `VerseFieldsToolset.AddVerseField` | `DANGEREUX_UNTESTE` | motif: Modifie et recompile un asset WidgetBlueprint |
| `VerseFieldsToolset.BindWidgetPropertyToVerseField` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `VerseFieldsToolset.DuplicateVerseField` | `DANGEREUX_UNTESTE` | motif: Modifie et recompile un asset WidgetBlueprint |
| `VerseFieldsToolset.EditVerseField` | `DANGEREUX_UNTESTE` | motif: Modifie et recompile un asset WidgetBlueprint |
| `VerseFieldsToolset.RemoveVerseField` | `DANGEREUX_UNTESTE` | motif: Modifie et recompile un asset WidgetBlueprint |
| `VerseToolset.Copy` | `DANGEREUX_UNTESTE` | motif: Cree des fichiers dans le projet |
| `VerseToolset.CreateDirectory` | `DANGEREUX_UNTESTE` | motif: Cree un dossier dans le projet |
| `VerseToolset.Delete` | `DANGEREUX_UNTESTE` | motif: Supprime des fichiers du projet |
| `VerseToolset.Move` | `DANGEREUX_UNTESTE` | motif: Renomme des fichiers du projet |
| `VerseToolset.Replace` | `DANGEREUX_UNTESTE` | motif: Modifie le code source Verse du projet |
| `VerseToolset.WriteFile` | `DANGEREUX_UNTESTE` | motif: Modifie le code source Verse du projet |
| `WidgetAnimationToolset.AddWidgetToAnimation` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `WidgetAnimationToolset.CreateWidgetAnimation` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `WidgetAnimationToolset.RemoveWidgetAnimation` | `DANGEREUX_UNTESTE` | motif: Supprime dans un asset WidgetBlueprint |
| `WidgetAnimationToolset.RemoveWidgetBinding` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `WidgetAnimationToolset.RenameWidgetAnimation` | `DANGEREUX_UNTESTE` | motif: Renomme dans un asset WidgetBlueprint |
| `WidgetAnimationToolset.SetWidgetAnimationDisplayLabel` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |
| `WidgetAnimationToolset.SetWidgetAnimationLength` | `DANGEREUX_UNTESTE` | motif: Modifie un asset WidgetBlueprint |

## À examiner · Autres outils exposés par UEFN (`11_autres_a_trier` — 52 outils)
*Responsable : À classifier manuellement*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `CurveTableTools.diff` | `INCONNU` | Returns a unified text diff between two CurveTable assets. |
| `DataTableTools.diff` | `INCONNU` | Returns a unified text diff between two DataTable assets. |
| `DataTableTools.search_row_structs` | `INCONNU` | Finds structs that can be used as a DataTable schema. |
| `GameplayTagsToolset.FindReferencersByTag` | `INCONNU` | motif: Pour "Creative" : un seul referent (/CRD_DBNO/Device_DBNO_V2.Device_DBNO_V2_C) ; aucun outil sur ne per |
| `GameplayTagsToolset.GetTagInfo` | `VERIFIE` | Renvoyer des informations detaillees sur une balise de jeu en particulier. |
| `GameplayTagsToolset.ListTags` | `VERIFIE` | Renvoyer les balises de jeu enregistrees dans le projet. |
| `GameplayTagsToolset.ListTagsInSource` | `VERIFIE` | Renvoyer toutes les balises de jeu definies dans une source de balises specifique. |
| `MVVMToolset.GetWidgetViewConfig` | `INCONNU` | Renvoyer la configuration de la vue MVVM. |
| `MVVMToolset.ListConversionFunctions` | `INCONNU` | Repertorier les fonctions de conversion disponibles pour un WidgetBlueprint qui lient une propriete source a u |
| `MVVMToolset.ListViewModels` | `VERIFIE` | Repertorier tous les ViewModel sous le chemin de recherche |
| `MVVMToolset.ListWidgetViewBindings` | `INCONNU` | Repertorier toutes les liaisons de vue sur le WidgetBlueprint |
| `MVVMToolset.ListWidgetViewEvents` | `INCONNU` | Repertoriez les proprietes d'evenement disponibles pour un WidgetBlueprint (c'est-a-dire un delegue de multidi |
| `MVVMToolset.ListWidgetViewModels` | `INCONNU` | Repertorier tous les ViewModel sur le WidgetBlueprint |
| `NiagaraToolset_Component.GetUserVariables` | `INCONNU` | Renvoyer toutes les valeurs de variables d'utilisateur actuellement definies sur le composant. |
| `NiagaraToolset_Component.GetVariable` | `VERIFIE` | Obtenir la valeur actuelle d'une variable utilisateur specifique sur le composant. |
| `NiagaraToolset_Component.SetSystem` | `VERIFIE` | Definit le systeme Niagara pour un composant. |
| `NiagaraToolset_Component.SetVariable` | `VERIFIE` | Definit la valeur d'une variable utilisateur sur le composant. |
| `NiagaraToolset_Info.UEnum_Info` | `VERIFIE` | Renvoyer des informations sur un UEnum et toutes ses valeurs. |
| `NiagaraToolset_System.GetAvailableDynamicInputs` | `VERIFIE` | Renvoyer toutes les ressources de module d'entree dynamique disponibles compatibles avec le type donne. |
| `NiagaraToolset_System.GetDataInterfaceSchema` | `VERIFIE` | Renvoyer le schema de propriete pour une classe d'interface de donnees specifique. |
| `NiagaraToolset_System.GetDynamicInputChain` | `VERIFIE` | Renvoyer la chaine recursive complete pour une entree dynamique : les metadonnees de topologie et les valeurs  |
| `NiagaraToolset_System.GetDynamicInputSchemaFromAsset` | `VERIFIE` | Renvoyer le schema pour une ressource d'entree dynamique. |
| `NiagaraToolset_System.GetEmitterData` | `VERIFIE` | Renvoyer les valeurs de propriete d'emetteur sous la forme d'un blob de chaine JSON unique dans PropertyValues |
| `NiagaraToolset_System.GetEmitterInputValues` | `VERIFIE` | Renvoyer toutes les valeurs d'entree resolues pour chaque module sur les quatre piles de scripts d'emetteurs. |
| `NiagaraToolset_System.GetEmitterSchema` | `VERIFIE` | Renvoyer le schema de propriete pour l'emetteur Niagara. |
| `NiagaraToolset_System.GetEmitterSummary` | `VERIFIE` | Renvoyer les metadonnees legeres de l'emetteur : nom, etat active, cible de simulation, classes de rendu. |
| `NiagaraToolset_System.GetModuleInputValues` | `VERIFIE` | Renvoyer les valeurs d'entree resolues pour un seul module. |
| `NiagaraToolset_System.GetModuleSchema` | `VERIFIE` | Renvoyer le schema d'un module et de toutes ses entrees. |
| `NiagaraToolset_System.GetModuleSchemaFromAsset` | `VERIFIE` | Renvoyer le schema d'une ressource de module. |
| `NiagaraToolset_System.GetRendererData` | `VERIFIE` | Renvoyer les valeurs de propriete du moteur de rendu. |
| `NiagaraToolset_System.GetRendererSchema` | `VERIFIE` | Renvoyer le schema de propriete pour une classe d'outil de rendu specifique. |
| `NiagaraToolset_System.GetScriptStackInputValues` | `VERIFIE` | Renvoyer toutes les valeurs d'entree resolues pour chaque module de la pile de scripts donnee. |
| `NiagaraToolset_System.GetStackInputData` | `VERIFIE` | Renvoyer la valeur d'entree d'un module de pile. |
| `NiagaraToolset_System.GetStackInputSchema` | `VERIFIE` | Renvoyer le schema pour une seule entree de module dans la pile. |
| `NiagaraToolset_System.GetStackIssues` | `VERIFIE` | Renvoyer tous les problemes de pile (erreurs, avertissements, informations) de la pile du module Niagara, y co |
| `NiagaraToolset_System.GetSystemCompileState` | `VERIFIE` | Renvoyer l'etat de compilation actuel d'un systeme Niagara : statut agrege, evenements de compilation par scri |
| `NiagaraToolset_System.GetSystemData` | `VERIFIE` | Renvoyer les valeurs de propriete systeme. |
| `NiagaraToolset_System.GetSystemDependencies` | `VERIFIE` | Renvoyer les quatre ensembles Used* (rendus, interfaces de donnees, modules, entrees dynamiques) recueillis au |
| `NiagaraToolset_System.GetSystemSchema` | `VERIFIE` | Renvoyer le schema de propriete pour le systeme Niagara. |
| `NiagaraToolset_System.GetSystemSummary` | `VERIFIE` | Renvoyer des metadonnees systeme legeres : nom, variables utilisateur et une entree recapitulative par emetteu |
| `NiagaraToolset_System.GetUserVariables` | `INCONNU` | motif: DefaultSystem n'a aucune variable utilisateur : [] coherent avec GetSystemSummary.userVariables, mais a |
| `ProgrammaticToolset.execute_tool_script` | `VERIFIE` | Execute a Python script against the toolset APIs. |
| `UMGToolSet.GetNamedSlots` | `INCONNU` | Renvoyer les emplacements nommes disponibles et leur contenu, le cas echeant (distincts de la hierarchie d'arb |
| `UMGToolSet.GetWidgetClassInfo` | `VERIFIE` | Renvoyer la categorie, la description et s'il s'agit d'un panneau pour une classe de widget unique. |
| `UMGToolSet.GetWidgetDescription` | `INCONNU` | Vidage complet des proprietes de chaque widget dans l'arborescence. |
| `UMGToolSet.GetWidgetTreeDepth` | `INCONNU` | Renvoyer la profondeur maximale de l'arbre de widgets. |
| `UMGToolSet.GetWidgets` | `INCONNU` | Renvoyer les informations de blueprint et tous les widgets dans l'ordre d'un parcours en profondeur. |
| `UMGToolSet.ListWidgetBlueprints` | `INCONNU` | Repertorier les blueprints de widget dans un dossier de contenu. |
| `UMGToolSet.ListWidgetClasses` | `VERIFIE` | Repertorier les classes de widgets disponibles, filtrees en option par sous-chaine de nom. |
| `WidgetAnimationToolset.FindWidgetAnimation` | `INCONNU` | Trouver une animation par nom interne. |
| `WidgetAnimationToolset.GetWidgetAnimationBindings` | `INCONNU` | Obtenir toutes les liaisons sur une animation de widget en tant qu'entrees FMovieSceneBindingProxy |
| `WidgetAnimationToolset.ListWidgetAnimations` | `INCONNU` | Lister toutes les animations sur un blueprint de widget |

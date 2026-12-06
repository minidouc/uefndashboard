# Répartition des commandes MCP UEFN par besoin & étape

- **Date de sonde :** `2026-12-06T14:46:15Z`
- **Mode :** `live_uefn_mcp` (`http://127.0.0.1:8000/mcp`)
- **Total :** **1429 outils** répartis sur **97 toolsets**
- **Diff vs octobre 2026 :** `+1277` nouveaux · `-236` disparus

## Changements détectés depuis octobre 2026
- **Nouveaux outils (1277) :** `AIAssistantToolset.GetDockedContext`, `AIAssistantToolset.GetProjectContext`, `ActorToolset.AddComponent`, `ActorToolset.AddTag`, `ActorToolset.Diff`, `ActorToolset.GetActorBounds`, `ActorToolset.GetActorTransform`, `ActorToolset.GetCanonicalActorState`, `ActorToolset.GetComponentActor`, `ActorToolset.GetComponentTransform`, `ActorToolset.GetComponents`, `ActorToolset.GetLabel`, `ActorToolset.GetParentComponent`, `ActorToolset.GetRootComponent`, `ActorToolset.GetTags`, `ActorToolset.HasTag`, `ActorToolset.LookAt`, `ActorToolset.RemoveComponent`, `ActorToolset.RemoveTag`, `ActorToolset.SetActorTransform`, `ActorToolset.SetComponentTransform`, `ActorToolset.SetLabel`, `ActorToolset.SetParentComponent`, `AgentSkillToolset.CreateSkill`, `AgentSkillToolset.GetSkills`, `AgentSkillToolset.ListSkills`, `AgentSkillToolset.UpdateSkill`, `AssetToolset.AddUserAssetTags`, `AssetToolset.CreateFolder`, `AssetToolset.Delete`, `AssetToolset.Duplicate`, `AssetToolset.Exists`, `AssetToolset.FindAssets`, `AssetToolset.FixUpRedirectors`, `AssetToolset.GetAssetClass`, `AssetToolset.GetAssetContentRoots`, `AssetToolset.GetAssetTags`, `AssetToolset.GetDependencies`, `AssetToolset.GetMetadataTags`, `AssetToolset.GetReferencers`
- **Outils disparus (236) :** `ActorTools.add_component`, `ActorTools.add_tag`, `ActorTools.diff`, `ActorTools.get_actor_bounds`, `ActorTools.get_actor_transform`, `ActorTools.get_component_actor`, `ActorTools.get_components`, `ActorTools.get_label`, `ActorTools.get_parent_component`, `ActorTools.get_root_component`, `ActorTools.get_tags`, `ActorTools.has_tag`, `ActorTools.look_at`, `ActorTools.remove_component`, `ActorTools.remove_tag`, `ActorTools.set_actor_transform`, `ActorTools.set_label`, `ActorTools.set_parent_component`, `AssetTools.create_folder`, `AssetTools.delete`, `AssetTools.duplicate`, `AssetTools.exists`, `AssetTools.find_assets`, `AssetTools.get_asset_class`, `AssetTools.get_asset_tags`, `AssetTools.get_dependencies`, `AssetTools.get_metadata_tags`, `AssetTools.get_referencers`, `AssetTools.is_dirty`, `AssetTools.list_folders`, `AssetTools.load_asset`, `AssetTools.move`, `AssetTools.reload_asset`, `AssetTools.save_assets`, `AssetTools.update_metadata_tags`, `CurveTableTools.add_key`, `CurveTableTools.add_row`, `CurveTableTools.create`, `CurveTableTools.diff`, `CurveTableTools.get_keys`

## Synthèse par besoin

| Catégorie | Étape / Besoin | Utilisé par | Nb outils |
| --- | --- | --- | ---: |
| `01_session_etat_editeur` | Phase 0/3 · Session, Preflight & État éditeur | Orchestrateur / Scripts preflight | **66** |
| `02_lecture_scene_relecture` | Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) | Scripts vérification & Validateurs | **452** |
| `03_pose_geometrie_graybox` | Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) | Outbox / Scripts pose | **85** |
| `04_assets_catalogue_import` | Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures | Outbox / Phase 5 Vrais objets | **100** |
| `05_devices_gameplay` | Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay | Game Designer / Outbox | **15** |
| `06_verse_code_build` | Phase 2A/3/5/7 · Code Verse, Compilation & Editables | Programmeur Verse / Scripts | **21** |
| `07_materiaux_lumiere_captures` | Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles | DA / Critique / Finitions | **133** |
| `08_persistance_save_rollback` | Toutes phases · Persistance (Save, is_dirty) & Rollback | Outbox / Sécurité | **10** |
| `09_memoire_perf_terrain` | Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape) | Optimisation / Audit | **37** |
| `10_dangereux_ou_interdits` | BLOQUÉ · Outils dangereux / destructifs / interdits | Coupe-circuit (ne jamais appeler sans humain) | **178** |
| `11_autres_a_trier` | À examiner · Autres outils exposés par UEFN | À classifier manuellement | **332** |

## Phase 0/3 · Session, Preflight & État éditeur (`01_session_etat_editeur` — 66 outils)
*Responsable : Orchestrateur / Scripts preflight*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AIAssistantToolset.GetDockedContext` | `NOUVEAU` | Renvoyer la disposition des onglets de l'UE et le contexte de l'éditeur dans la fenêtre hébergeant l'assistant |
| `AIAssistantToolset.GetProjectContext` | `NOUVEAU` | Renvoyer des informations importantes sur le projet actuel et/ou l'utilisateur actuel |
| `AgentSkillToolset.CreateSkill` | `NOUVEAU` | Créer une nouvelle AgentSkill. Cette fonction doit être appelée UNIQUEMENT après avoir obtenu une instruction  |
| `AgentSkillToolset.GetSkills` | `NOUVEAU` | Renvoyer des informations détaillées sur un ensemble spécifique d'AgentSkills. |
| `AgentSkillToolset.ListSkills` | `NOUVEAU` | Obtenir un résumé de tous les AgentSkills du projet. |
| `AgentSkillToolset.UpdateSkill` | `NOUVEAU` | Mettre à jour une AgentSkill existante. Cette fonction doit être appelée UNIQUEMENT après avoir obtenu une ins |
| `CanvasToolset.GetProvenanceLog` | `NOUVEAU` | Returns JSON carrying a provenance log as one string field, plus the number of lines in it. Shape: {"log":..., |
| `EditorAppToolset.AddAssetsToCollection` | `VERIFIE` | Ajouter des ressources à la collection spécifiée. |
| `EditorAppToolset.CloseEditorForAsset` | `NOUVEAU` | Closes every asset editor open for the specified asset. |
| `EditorAppToolset.CreateCollection` | `VERIFIE` | Créer une nouvelle collection statique. |
| `EditorAppToolset.ExitEditor` | `NOUVEAU` | Demander la fermeture de l'application de l'éditeur. Mettre la demande en file d'attente pour le prochain tick |
| `EditorAppToolset.FocusOnActors` | `INCONNU` | Repositionner la caméra de l'éditeur de niveau pour faire le focus sur les acteurs spécifiés. Ne peut pas être |
| `EditorAppToolset.GetActiveEditorModes` | `VERIFIE` | Renvoyer les identifiants des modes d’éditeur actuellement actifs. Plus d’un mode peut être actif à la fois ;  |
| `EditorAppToolset.GetAssetEditorSelection` | `NOUVEAU` | Obtenir la sélection dans l'éditeur de la ressource donnée (p. ex. les nœuds de graphe sélectionnés dans un éd |
| `EditorAppToolset.GetAssetThumbnails` | `VERIFIE` | Renvoyer les vignettes mises en cache existantes des ressources (les images affichées par le navigateur de con |
| `EditorAppToolset.GetCollectionAssets` | `VERIFIE` | Renvoyer les ressources de la collection spécifiée. |
| `EditorAppToolset.GetContentBrowserPath` | `INCONNU` | Obtenir le chemin actuel du navigateur de contenu actif. |
| `EditorAppToolset.GetOpenAssets` | `INCONNU` | Obtenir la liste des ressources actuellement ouvertes dans les éditeurs de ressources. |
| `EditorAppToolset.GetPivotLocation` | `NOUVEAU` | Obtenir l'emplacement actuel du pivot du gadget de transformation de l'éditeur. |
| `EditorAppToolset.GetSelectedActors` | `VERIFIE` | Obtenir les acteurs actuellement sélectionnés dans l'éditeur de niveau. |
| `EditorAppToolset.GetSelectedAssets` | `VERIFIE` | Obtenir la liste des ressources sélectionnées dans le navigateur de contenu. |
| `EditorAppToolset.GetSelectedOutlinerFolders` | `INCONNU` | Obtenir les chemins d’accès aux dossiers sélectionnés dans tous les organiseurs de scène ouverts. |
| `EditorAppToolset.GetShowFlag` | `VERIFIE` | Lire si un indicateur d’affichage de moteur nommé est actuellement activé sur le hublot actif de l’éditeur de  |
| `EditorAppToolset.GetVisibleActors` | `VERIFIE` | Renvoyer tous les acteurs du niveau actuel dont les limites se recoupent avec le frustum du hublot. @renvoyer  |
| `EditorAppToolset.ListCollections` | `VERIFIE` | Répertorier toutes les collections dans le navigateur de contenu. |
| `EditorAppToolset.ListShowFlags` | `VERIFIE` | Répertorier chaque indicateur d’affichage du moteur avec son nom d’affichage et son groupe d’éditeur. |
| `EditorAppToolset.OpenEditorForAsset` | `INCONNU` | Ouvrir un éditeur de ressources pour la ressource spécifiée. |
| `EditorAppToolset.ScreenCoordsToWorld` | `VERIFIE` | Rechercher la position dans le monde de l’objet solide le plus proche à un ensemble donné de coordonnées d’esp |
| `EditorAppToolset.SelectActors` | `VERIFIE` | Sélectionne les acteurs spécifiés dans la scène actuelle. |
| `EditorAppToolset.SelectAssetEditorObjects` | `NOUVEAU` | Définir la sélection dans l'éditeur de la ressource donnée, en remplaçant la sélection actuelle. Pris en charg |
| `EditorAppToolset.SelectAssets` | `VERIFIE` | Sélectionner les ressources spécifiées dans le navigateur de contenu. Se termine après l’application de la sél |
| `EditorAppToolset.SelectOutlinerFolders` | `INCONNU` | Sélectionner les dossiers spécifiés dans chaque organisateur de scène ouvert. Remplacer la sélection de dossie |
| `EditorAppToolset.SetContentBrowserPath` | `INCONNU` | Parcourir le navigateur de contenu actif jusqu’au chemin de dossier spécifié. |
| `EditorAppToolset.SetEditorMode` | `VERIFIE` | Activer le mode d’éditeur spécifié. Transmettre "EM_Default" (ou une chaîne vide) pour revenir au mode Placeme |
| `EditorAppToolset.SetPivotLocation` | `NOUVEAU` | Définir l'emplacement du pivot du gadget de transformation de l'éditeur. |
| `EditorAppToolset.SetShowFlag` | `VERIFIE` | Activer/désactiver un indicateur d’affichage de moteur nommé sur le hublot actif de l’éditeur de niveau (par e |
| `EditorAppToolset.ShowNotification` | `INCONNU` | Afficher une notification d’éditeur transitoire (toast Slate, en bas à droite). |
| `EditorAppToolset.WorldPosToScreenCoords` | `VERIFIE` | Convertir une position dans l’espace du monde en espace-écran normalisé basé sur la caméra du hublot de l’édit |
| `LevelSequenceEditorBlueprintLibrary.GetCurrentLevelSequence` | `NOUVEAU` | Obtenir la ressource de séquence de niveau racine actuellement ouverte |
| `LevelSequenceEditorSubsystem.RefreshCurrentLevelSequenceAsync` | `NOUVEAU` | Refresh the current sequence and wait for the editor world to tick. |
| `LevelToolset.GetCurrentLevel` | `NOUVEAU` | Renvoyer le chemin vers la ressource du niveau actuel. |
| `LogsToolset.GetLogCategories` | `VERIFIE` | Renvoyer une liste triée des catégories de journaux. |
| `LogsToolset.GetLogEntries` | `VERIFIE` | Renvoyer les entrées de registre d'un fichier de registre Lit par défaut le fichier de registre de la session  |
| `LogsToolset.GetVerbosity` | `VERIFIE` | Renvoyer le niveau de verbosité actuel pour une catégorie de journal. |
| `LogsToolset.SetVerbosity` | `VERIFIE` | Sets the verbosity level for a log category. |
| `PythonScriptingTools.get_symbol` | `NOUVEAU` | Returns the documentation of a registered tool, or of a type, function, method, or property in the `unreal` Py |
| `PythonScriptingTools.read_me` | `NOUVEAU` | Usage instructions for execute_python. Call this once per conversation before using execute_python.  Explains  |
| `PythonScriptingTools.search_symbols` | `NOUVEAU` | Searches the registered tools and the `unreal` Python API for types, functions, methods, and properties.  Sear |
| `RigMapperAuthoringSubsystem.CloseSession` | `NOUVEAU` | End a session that no definition editor is showing, discarding unsaved authoring state and freeing its preview |
| `RigMapperAuthoringSubsystem.GetSession` | `NOUVEAU` | State of the definition's Pose Pairs session. Returns bExists=false if none is open; never creates a session o |
| `RigMapperAuthoringSubsystem.ListSessions` | `NOUVEAU` | Every live open Pose Pairs session; dead entries are skipped without shutting them down. |
| `RigMapperAuthoringSubsystem.LoadSession` | `NOUVEAU` | Replace the session with one saved by SaveSession or the Pose Pairs tab for this definition. |
| `RigMapperAuthoringSubsystem.OpenSession` | `NOUVEAU` | Open an empty Pose Pairs session if needed, creating its editor graph if absent. Existing sessions are unchang |
| `RigMapperAuthoringSubsystem.SaveSession` | `NOUVEAU` | Save the authoring session (rigs, poses, examples) to a JSON file. Unrelated to saving the definition. |
| `SessionToolset.GetClientLogEntries` | `INCONNU` | Search the log of the launched play-in-client client for a pattern, case-insensitively, by regex. It holds cli |
| `SessionToolset.GetGameState` | `VERIFIE` | Get the state of the in-game match on the connected server. |
| `SessionToolset.GetSessionStatus` | `VERIFIE` | Get the connection status of the play-in-client session. |
| `SessionToolset.ListClients` | `NOUVEAU` | List the game clients connected to the session that tools with a client_id parameter can run on. |
| `UMGDebuggerSubsystem.ClearWidgetLifetimeLog` | `NOUVEAU` | Discards all captured events. |
| `UMGDebuggerSubsystem.GetWidgetLifetimeLogStatus` | `NOUVEAU` | Returns whether recording is running plus how many events are held and were dropped. |
| `UMGDebuggerSubsystem.ShowWidgetLifetimeLogWindow` | `NOUVEAU` | Opens or focuses the Widget Lifetime Log editor tab, which shows the same recording. Returns false without a S |
| `UMGDebuggerSubsystem.StartWidgetLifetimeLogging` | `NOUVEAU` | Starts recording Constructed, Destructed and Rebuilt events for every user widget, discarding events already c |
| `UMGDebuggerSubsystem.StopWidgetLifetimeLogging` | `NOUVEAU` | Stops recording. Captured events stay queryable until ClearWidgetLifetimeLog or the next start. |
| `ValkyriePythonToolset.EnablePythonForMainProject` | `NOUVEAU` | Enables the main UEFN project's Python setting and saves its local Python preference as enabled. Allows projec |
| `ValkyriePythonToolset.IsPythonReadyForMainProject` | `NOUVEAU` | Éditeur / Session / Logs / Skills |
| `WidgetFinderSubsystem.GetServiceStatus` | `NOUVEAU` | Read the service state without changing it, to check it is up or that a start stored something. |

## Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) (`02_lecture_scene_relecture` — 452 outils)
*Responsable : Scripts vérification & Validateurs*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorToolset.AddComponent` | `NOUVEAU` | Ajouter un composant à une instance d'acteur ou à un blueprint |
| `ActorToolset.Diff` | `NOUVEAU` | Renvoyer les différences textuelles lisibles entre deux acteurs  Comparer les classes des acteurs, leurs propr |
| `ActorToolset.GetActorBounds` | `NOUVEAU` | Renvoyer la boîte englobante d'un acteur. |
| `ActorToolset.GetActorTransform` | `NOUVEAU` | Renvoyer la position, la rotation et l'échelle d'un acteur. |
| `ActorToolset.GetCanonicalActorState` | `NOUVEAU` | Renvoyer une forme canonique d'un acteur (ou du CDO d'un blueprint) compatible avec JSON pour la comparaison.  |
| `ActorToolset.GetComponentActor` | `NOUVEAU` | Renvoyer l'acteur qui possède le composant spécifié. |
| `ActorToolset.GetComponentTransform` | `NOUVEAU` | Renvoyer la position, la rotation et l'échelle d'un composant de scène. |
| `ActorToolset.GetComponents` | `NOUVEAU` | Renvoyer les composants qu'un acteur contient. |
| `ActorToolset.GetLabel` | `NOUVEAU` | Renvoyer le nom lisible d'un acteur tel qu'il apparaît dans l'éditeur. |
| `ActorToolset.GetParentComponent` | `NOUVEAU` | Renvoyer le composant parent auquel ce composant est attaché, le cas échéant. |
| `ActorToolset.GetRootComponent` | `NOUVEAU` | Renvoyer le composant racine d'un acteur, le cas échéant. |
| `ActorToolset.GetTags` | `NOUVEAU` | Returns the list of Actor tags on an actor. |
| `ActorToolset.HasTag` | `NOUVEAU` | Returns whether an actor has a specific Actor tag. |
| `ActorToolset.LookAt` | `NOUVEAU` | Faire pivoter un acteur afin que son vecteur avant pointe vers une position dans l'espace du monde. |
| `ActorToolset.SetComponentTransform` | `NOUVEAU` | Mettre à jour la position, la rotation et/ou l'échelle d'un composant de scène. Tout élément non fourni conser |
| `ActorToolset.SetParentComponent` | `NOUVEAU` | Sets the parent for the specified scene component.  For blueprint actors, passing a component as the parent of |
| `BYOKAuthoringLibrary.GetGuide` | `NOUVEAU` | Read this first. Markdown: the workflow to add a provider, the preset format, and the pitfalls. |
| `BYOKAuthoringLibrary.GetInstallResult` | `NOUVEAU` | {"state": "awaiting_user"} until the user answers, then the outcome Install describes, or "failed"/"expired". |
| `BYOKAuthoringLibrary.GetPreset` | `NOUVEAU` | The preset file text of a loaded provider. Use the bundled presets as working examples. |
| `BYOKAuthoringLibrary.GetSchema` | `NOUVEAU` | The JSON Schema of a provider preset, generated from the loader's own tables. |
| `BYOKAuthoringLibrary.GetTestResult` | `NOUVEAU` | {"state": "awaiting_user"} until the user answers, {"state": "refused"} on a refusal, {"state": "failed"} when |
| `BYOKAuthoringLibrary.ListProviders` | `NOUVEAU` | Every loaded provider: capabilities, params, source (bundled or override), and whether a key is set. |
| `CanvasCardToolset.GetCardImages` | `NOUVEAU` | Completes with every image in the first row of a Card's selected result, labelled with its output name as List |
| `CanvasCardToolset.GetCardSchema` | `NOUVEAU` | Returns JSON {type, displayName, inputs:[{name,type,accepts?}], outputs:[{name,type}], settings:[{name,type,op |
| `CanvasCardToolset.GetSelectedCards` | `NOUVEAU` | Returns a JSON array of the Cards the user has selected in the canvas's open editor: {guid, type, label, frame |
| `CanvasCardToolset.ListCardActions` | `NOUVEAU` | Returns JSON {"preferred":[type],"all":[{type,displayName}]} naming the Card types the given Cards can feed to |
| `CanvasCardToolset.ListCardTypes` | `NOUVEAU` | Returns a JSON array of the Card types AddCard and ApplyCardAction accept: {type, displayName, category, topLe |
| `CanvasCardToolset.ListCards` | `NOUVEAU` | Returns a JSON array of the canvas's Cards in Frame order, or {"error":...}. Each entry: {guid, type, label, f |
| `CanvasToolset.GetArtifactMetadata` | `NOUVEAU` | Returns JSON holding the metadata values of one artifact. Shape: {"artifactId":...,"key"?:...,"values":{key:va |
| `CanvasToolset.GetCanvasId` | `NOUVEAU` | Return the target canvas's unique id as a hyphenated GUID, or "error: ...". The id stays the same across saves |
| `CanvasToolset.GetItemImage` | `NOUVEAU` | Returns a UToolCallAsyncResultImage that completes with the item's current image output loaded from its durabl |
| `CanvasToolset.GetItemResult` | `NOUVEAU` | Returns JSON describing the latest result for the item identified by Guid. Shape: {"type":..., "durablePath"?, |
| `CanvasToolset.GetProvenanceRecord` | `NOUVEAU` | Returns JSON describing one provenance action in full. Shape: {"actionId":...,"actionType":...,"timestamp":... |
| `CanvasToolset.ListBackends` | `NOUVEAU` | Returns a JSON array of registered generation backends for the given GeneratorType ("Image", "Mesh", or "Text" |
| `ControlRigSequencerEditorLibrary.BatchGetControlTransforms` | `NOUVEAU` | Get an array per frame of specified control rig transforms for the specified control names. |
| `ControlRigSequencerEditorLibrary.BatchGetControlTransformsAsync` | `NOUVEAU` | BatchGetControlTransforms read after the next editor world tick. See BatchGetControlTransforms for the paramet |
| `ControlRigSequencerEditorLibrary.GetActorWorldTransform` | `NOUVEAU` | Obtenir la transformation du monde des acteurs à un moment spécifique |
| `ControlRigSequencerEditorLibrary.GetActorWorldTransforms` | `NOUVEAU` | Obtenir les transformations du monde des acteurs à des moments spécifiques |
| `ControlRigSequencerEditorLibrary.GetActorWorldTransformsAsync` | `NOUVEAU` | GetActorWorldTransforms read after the next editor world tick. See GetActorWorldTransforms for the parameters. |
| `ControlRigSequencerEditorLibrary.GetAnimLayerIndex` | `NOUVEAU` | Get the index of an anim layer in the level sequence open in Sequencer |
| `ControlRigSequencerEditorLibrary.GetAnimLayerProperties` | `NOUVEAU` | Get an anim layer's name, mute, lock, weight, type and keyed state, as the Animation Layers panel shows them.  |
| `ControlRigSequencerEditorLibrary.GetAnimLayers` | `NOUVEAU` | Get the anim layers of the level sequence open in Sequencer. With the default bAddIfDoesNotExist this adds ani |
| `ControlRigSequencerEditorLibrary.GetAnimationModeSettings` | `NOUVEAU` | Get the Animation Mode viewport display preferences. These are editor-wide user preferences and never change s |
| `ControlRigSequencerEditorLibrary.GetConstraintKeys` | `NOUVEAU` | Get the constraint keys for the specified constraint |
| `ControlRigSequencerEditorLibrary.GetConstraintsForHandle` | `NOUVEAU` | Get all constraints for this object, which is described by a transformable handle |
| `ControlRigSequencerEditorLibrary.GetConstraintsForObject` | `NOUVEAU` | Get the constraints whose child is an object, identified the same way as in AddConstraintBetween. Raises a scr |
| `ControlRigSequencerEditorLibrary.GetControlRigAvailableSpaces` | `NOUVEAU` | Get the spaces the level editor's space picker lists for a control after its default parent and world, in pick |
| `ControlRigSequencerEditorLibrary.GetControlRigControls` | `NOUVEAU` | Get the controls of a Control Rig in hierarchy order, with each control's value type. |
| `ControlRigSequencerEditorLibrary.GetControlRigControlsVisible` | `NOUVEAU` | Whether a Control Rig's control shapes are visible in the viewport; with ModuleName, a module of a modular rig |
| `ControlRigSequencerEditorLibrary.GetControlRigOverrides` | `NOUVEAU` | Get the control setting overrides on a Control Rig instance, from every override asset linked to it. Raises a  |
| `ControlRigSequencerEditorLibrary.GetControlRigPoseAssetControls` | `NOUVEAU` | Get the names of the controls stored in a pose asset. Raises a script error if the pose asset is null. |
| `ControlRigSequencerEditorLibrary.GetControlRigPriorityOrder` | `NOUVEAU` | Get the Control Rig track's priority order; tracks with a higher priority evaluate first. |
| `ControlRigSequencerEditorLibrary.GetControlRigRotationOrder` | `NOUVEAU` | Get a control's rotation order in its Control Rig track: its override, if any, and the order the rig asset aut |
| `ControlRigSequencerEditorLibrary.GetControlRigSectionTransformMask` | `NOUVEAU` | Get which transform and weight channels a Control Rig section animates (its Active Channels). |
| `ControlRigSequencerEditorLibrary.GetControlRigSpaceKeys` | `NOUVEAU` | Get the control's space keys in time order, each with the space as SetControlRigSpace takes it. Raises a scrip |
| `ControlRigSequencerEditorLibrary.GetControlRigWorldTransform` | `NOUVEAU` | Obtenir la transformation du monde du Control Rig à un moment spécifique |
| `ControlRigSequencerEditorLibrary.GetControlRigWorldTransforms` | `NOUVEAU` | Obtenir les Transformations du Monde du Contrôleur à des moments spécifiques |
| `ControlRigSequencerEditorLibrary.GetControlRigWorldTransformsAsync` | `NOUVEAU` | GetControlRigWorldTransforms read after the next editor world tick. See GetControlRigWorldTransforms for the p |
| `ControlRigSequencerEditorLibrary.GetControlRigs` | `NOUVEAU` | Obtenir tous les rigs de contrôle et leurs liaisons dans la séquence de niveau |
| `ControlRigSequencerEditorLibrary.GetControlValues` | `NOUVEAU` | Obtenir une matrice par image des valeurs du squelette de contrôle spécifié pour les noms de contrôle spécifié |
| `ControlRigSequencerEditorLibrary.GetControlValuesAsync` | `NOUVEAU` | GetControlValues read after the next editor world tick. See GetControlValues for the parameters. |
| `ControlRigSequencerEditorLibrary.GetControlsMask` | `NOUVEAU` | Whether the section animates the given control (true) or has it masked out (false). |
| `ControlRigSequencerEditorLibrary.GetDefaultParentKey` | `NOUVEAU` | Get the key that names a control's default parent, for use as a space in SetControlRigSpace. |
| `ControlRigSequencerEditorLibrary.GetFKControlRigActiveControls` | `NOUVEAU` | Get the controls an FK Control Rig animates, as its Select Bones To Animate dialog shows them checked. Raises  |
| `ControlRigSequencerEditorLibrary.GetFKControlRigApplyMode` | `NOUVEAU` | Get FKControlRig Apply Mode. The rig must be an FK Control Rig. |
| `ControlRigSequencerEditorLibrary.GetLinkedAnimSequences` | `NOUVEAU` | Get the Anim Sequences linked to a binding, with each link's export settings, as Create Linked Animation Seque |
| `ControlRigSequencerEditorLibrary.GetLinkedAnimTrack` | `NOUVEAU` | Obtenir la piste d'animation associée à la liaison en question (recherche en lecture seule). |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigBool` | `NOUVEAU` | Get ControlRig Control's bool value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigBools` | `NOUVEAU` | Get ControlRig Control's bool values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigEulerTransform` | `NOUVEAU` | Get ControlRig Control's EulerTransform value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigEulerTransforms` | `NOUVEAU` | Get ControlRig Control's EulerTransform values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigFloat` | `NOUVEAU` | Get ControlRig Control's float value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigFloats` | `NOUVEAU` | Get ControlRig Control's float values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigInt` | `NOUVEAU` | Get ControlRig Control's integer value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigInts` | `NOUVEAU` | Get ControlRig Control's integer values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigPosition` | `NOUVEAU` | Get ControlRig Control's Position value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigPositions` | `NOUVEAU` | Get ControlRig Control's Position values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigRotator` | `NOUVEAU` | Get ControlRig Control's Rotator value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigRotators` | `NOUVEAU` | Get ControlRig Control's Rotator values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigScale` | `NOUVEAU` | Get ControlRig Control's Scale value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigScales` | `NOUVEAU` | Get ControlRig Control's Scale values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigTransform` | `NOUVEAU` | Get ControlRig Control's Transform value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigTransformNoScale` | `NOUVEAU` | Get ControlRig Control's TransformNoScale value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigTransformNoScales` | `NOUVEAU` | Get ControlRig Control's TransformNoScale values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigTransforms` | `NOUVEAU` | Get ControlRig Control's Transform values at specific times |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigVector2D` | `NOUVEAU` | Get ControlRig Control's Vector2D value at a specific time |
| `ControlRigSequencerEditorLibrary.GetLocalControlRigVector2Ds` | `NOUVEAU` | Get ControlRig Control's Vector2D values at specific times |
| `ControlRigSequencerEditorLibrary.GetOrCreateLinkedAnimTrack` | `NOUVEAU` | Rechercher ou créer la piste d'animation liée pour la liaison donnée. Identique à Configurer le précalcul auto |
| `ControlRigSequencerEditorLibrary.GetSelectedControlRigControls` | `NOUVEAU` | Get the names of a Control Rig's selected controls. |
| `ControlRigSequencerEditorLibrary.GetSelectionSetActors` | `NOUVEAU` | Get the actors selection sets act on in the focused level sequence. Raises a script error if no level sequence |
| `ControlRigSequencerEditorLibrary.GetSelectionSetInfos` | `NOUVEAU` | Get the selection sets of the level sequence focused in Sequencer, sorted by row. Raises a script error if no  |
| `ControlRigSequencerEditorLibrary.GetSelectionSets` | `NOUVEAU` | Get the selection sets of the level sequence open in Sequencer. With the default bAddIfDoesNotExist this adds  |
| `ControlRigSequencerEditorLibrary.GetSpaceChannel` | `NOUVEAU` | Get the space channel for the specified control rig and control name. Spaces always live on the first section. |
| `ControlRigSequencerEditorLibrary.GetVisibleControlRigs` | `NOUVEAU` | Get the Control Rigs shown by Animation Mode in the level editor. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.GetWorldSpaceReferenceKey` | `NOUVEAU` | Get the key that names world space, for use as a space in SetControlRigSpace. |
| `ControlRigSequencerEditorLibrary.SetAnimLayerProperties` | `NOUVEAU` | Set an anim layer's name, mute, lock, weight, type and keyed state; only the properties that differ from the l |
| `ControlRigSequencerEditorLibrary.SetSelectionSetProperties` | `NOUVEAU` | Set a selection set's name, color and row. Only the fields that differ are applied, in one undo step. Raises a |
| `CrashDiagnosticsToolset.GetCrashDetails` | `NOUVEAU` | Renvoyer les détails complets d'un plantage spécifique par son GUID. Utiliser ceci après avoir obtenu un résum |
| `CrashDiagnosticsToolset.GetRecentCrashes` | `NOUVEAU` | Renvoyer des résumés des plantages récents de l'Unreal Editor des sessions précédentes, triés du plus récent a |
| `DataflowScriptingSubsystem.GetDataflowFromAsset` | `NOUVEAU` | Returns the Dataflow graph an asset is generated from, embedded or referenced (e.g. the graph of a cloth asset |
| `DataflowScriptingSubsystem.GetDataflowInfo` | `NOUVEAU` | Returns the graphs and variables of a Dataflow asset. |
| `DataflowScriptingSubsystem.GetDataflowInstanceInfo` | `NOUVEAU` | Returns what an asset generated by a Dataflow graph keeps besides the graph: its terminal node and the values  |
| `DataflowScriptingSubsystem.GetGraphInfo` | `NOUVEAU` | Graphs |
| `DataflowScriptingSubsystem.GetNodeInfo` | `NOUVEAU` | Nodes |
| `DataflowScriptingSubsystem.GetNodeTypeInfo` | `NOUVEAU` | Returns a registered node type with the pins and editable properties of a new node of that type. |
| `DataflowScriptingSubsystem.ListDataflowAssetClasses` | `NOUVEAU` | Lists the asset classes whose assets can have a Dataflow graph: those generated by one (e.g. a cloth asset), a |
| `DataflowScriptingSubsystem.ListDataflowTemplates` | `NOUVEAU` | Lists the templates registered for an asset class, including those registered for its parent classes. |
| `DataflowScriptingSubsystem.ListNodeTypes` | `NOUVEAU` | Lists the node types that can be added, including the nodes running the sub-graphs and reading the variables o |
| `DataflowScriptingSubsystem.SetNodeProperties` | `NOUVEAU` | Sets properties of a node, as listed in FDataflowNodeInfo::Properties, as one undo step. The node updates as w |
| `DeformerGraphScriptingSubsystem.GetDeformerInfo` | `NOUVEAU` | Returns the compile status, graphs, variables, resources and component bindings of a deformer. |
| `DeformerGraphScriptingSubsystem.GetGraphInfo` | `NOUVEAU` | Graphs |
| `DeformerGraphScriptingSubsystem.GetKernelInfo` | `NOUVEAU` | Kernels |
| `DeformerGraphScriptingSubsystem.GetLoopInfo` | `NOUVEAU` | Lecture scène / Niveau / Propriétés |
| `DeformerGraphScriptingSubsystem.GetNodeInfo` | `NOUVEAU` | Nodes |
| `DeformerGraphScriptingSubsystem.ListComponentSources` | `NOUVEAU` | List Component Sources |
| `DeformerGraphScriptingSubsystem.ListDataTypes` | `NOUVEAU` | List Data Types |
| `DeformerGraphScriptingSubsystem.ListNodeTypes` | `NOUVEAU` | Lists the node types that can be added to the deformer's graphs, including nodes reading its own variables, re |
| `DoodleScriptSubsystem.GetDebugCanvasScene` | `NOUVEAU` | Returns the drawing of the doodle debug canvas tab. Raises error if the tab is not open. |
| `DoodleScriptSubsystem.GetLevelEditorScene` | `NOUVEAU` | Returns the drawing of the doodle overlay on the active level editor viewport. Raises error if the overlay is  |
| `DoodleScriptSubsystem.GetObjectsUnderPrimitives` | `NOUVEAU` | Returns the objects that primitives of a scene are drawn over, as the level editor viewport shows them, in the |
| `DoodleScriptSubsystem.GetSceneInfo` | `NOUVEAU` | Returns the primitives of a scene. |
| `DoodleScriptSubsystem.GetScenes` | `NOUVEAU` | Returns the doodle scenes registered within a scope. The level editor drawing is not one of them. |
| `ForgeToolset.ListPanels` | `NOUVEAU` | List currently discoverable Forge panels from the live panel roots.  The JSON result contains each panel's id, |
| `LevelSequenceEditorBlueprintLibrary.CreateLevelSequence` | `NOUVEAU` | Create a new Level Sequence asset without allowing an existing asset to be overwritten. |
| `LevelSequenceEditorBlueprintLibrary.EmptySelection` | `NOUVEAU` | Empties the current selection. Does nothing when no Sequencer is open. |
| `LevelSequenceEditorBlueprintLibrary.GetDirectlySelectedFolders` | `NOUVEAU` | Gets only folders explicitly selected in the outliner. Returns an empty array when no Sequencer is open. |
| `LevelSequenceEditorBlueprintLibrary.GetFocusedLevelSequence` | `NOUVEAU` | Get the focused level sequence, which may be a subsequence of the opened root sequence. Returns nullptr when n |
| `LevelSequenceEditorBlueprintLibrary.GetGlobalPosition` | `NOUVEAU` | Obtenir la position de tête de lecture globale actuelle |
| `LevelSequenceEditorBlueprintLibrary.GetLoopMode` | `NOUVEAU` | Obtenir le mode boucle (remarque : il s'agit d'une préférence de l'utilisateur) |
| `LevelSequenceEditorBlueprintLibrary.GetPlaybackSpeed` | `NOUVEAU` | Obtenir la vitesse de lecture de la séquence de niveau actuelle |
| `LevelSequenceEditorBlueprintLibrary.GetSelectedBindings` | `NOUVEAU` | Gets the currently selected object bindings for the focused sequence. |
| `LevelSequenceEditorBlueprintLibrary.GetSelectedChannels` | `NOUVEAU` | Obtient les canaux actuellement sélectionnés. |
| `LevelSequenceEditorBlueprintLibrary.GetSelectedFolders` | `NOUVEAU` | Gets selected folders, including parent folders of selected tracks or bindings. Returns an empty array when no |
| `LevelSequenceEditorBlueprintLibrary.GetSelectedSections` | `NOUVEAU` | Gets the currently selected sections, or an empty array when no Sequencer is open. |
| `LevelSequenceEditorBlueprintLibrary.GetSelectedTracks` | `NOUVEAU` | Gets the currently selected tracks, or an empty array when no Sequencer is open. |
| `LevelSequenceEditorBlueprintLibrary.GetSelectionRangeEnd` | `NOUVEAU` | Obtenir l'image de fin de la plage de sélection. |
| `LevelSequenceEditorBlueprintLibrary.GetSelectionRangeStart` | `NOUVEAU` | Obtenir l'image de début de la plage de sélection. |
| `LevelSequenceEditorBlueprintLibrary.GetSubSequenceHierarchy` | `NOUVEAU` | Obtenir la hiérarchie des sous-sections de la séquence actuelle jusqu'à la section associée à la séquence séle |
| `LevelSequenceEditorBlueprintLibrary.GetTrackFilterNames` | `NOUVEAU` | Gets available localized filter display names, or an empty array when no Sequencer is open. |
| `LevelSequenceEditorBlueprintLibrary.IsLevelSequenceLocked` | `NOUVEAU` | Vérifiez si la séquence de niveau actuelle et ses descendants sont verrouillés pour l'édition. |
| `LevelSequenceEditorBlueprintLibrary.IsPlaying` | `NOUVEAU` | Vérifiez si la séquence est en cours de lecture. |
| `LevelSequenceEditorBlueprintLibrary.IsTrackFilterActive` | `NOUVEAU` | Checks active state by the filter's localized display name. Unknown names and a closed Sequencer return false. |
| `LevelSequenceEditorBlueprintLibrary.SelectBindings` | `NOUVEAU` | Adds bindings of the focused sequence to the selection without clearing it. Raises an error when no Sequencer  |
| `LevelSequenceEditorBlueprintLibrary.SelectChannels` | `NOUVEAU` | Adds channels to the selection without clearing it. A channel name matches a channel of the section or the lab |
| `LevelSequenceEditorBlueprintLibrary.SelectFolders` | `NOUVEAU` | Adds folders from the focused sequence to the selection without clearing it. Raises an error when no Sequencer |
| `LevelSequenceEditorBlueprintLibrary.SelectSections` | `NOUVEAU` | Adds sections from the focused sequence to the selection without clearing it. Raises an error when no Sequence |
| `LevelSequenceEditorBlueprintLibrary.SelectTracks` | `NOUVEAU` | Adds tracks from the focused sequence to the selection without clearing it. Raises an error when no Sequencer  |
| `LevelSequenceEditorBlueprintLibrary.SetLockLevelSequence` | `NOUVEAU` | Définit le verrouillage de la séquence de niveau actuelle et de ses descendants pour l'édition. |
| `LevelSequenceEditorBlueprintLibrary.SetLoopMode` | `NOUVEAU` | Définir le mode boucle (remarque : il s'agit d'une préférence de l'utilisateur) |
| `LevelSequenceEditorBlueprintLibrary.SetPlaybackSpeed` | `NOUVEAU` | Set playback speed of the current level sequence. Negative speeds play in reverse; zero and non-finite speeds  |
| `LevelSequenceEditorBlueprintLibrary.SetSelectionRangeEnd` | `NOUVEAU` | Définir l'image de fin de la plage de sélection. |
| `LevelSequenceEditorBlueprintLibrary.SetSelectionRangeStart` | `NOUVEAU` | Définir l'image de début de la plage de sélection. |
| `LevelSequenceEditorBlueprintLibrary.SetTrackFilterActive` | `NOUVEAU` | Sets the specified track filter to be on or off by display name, ignoring case. Raises an error when no Sequen |
| `LevelSequenceEditorSubsystem.AddActors` | `NOUVEAU` | Ajoute des acteurs existants au Sequencer. Les pistes seront automatiquement ajoutées en fonction des paramètr |
| `LevelSequenceEditorSubsystem.AddActorsByName` | `NOUVEAU` | Add all actors in the Sequencer playback world whose labels match the supplied names. Raises an error when no  |
| `LevelSequenceEditorSubsystem.AddActorsToBinding` | `NOUVEAU` | Affecte les acteurs donnés à la liaison |
| `LevelSequenceEditorSubsystem.BakeTransformWithSettings` | `NOUVEAU` | Précalculer une transformation |
| `LevelSequenceEditorSubsystem.CloseCurveEditor` | `NOUVEAU` | Close the Curve Editor for the active Sequencer. Requires an active Sequencer. |
| `LevelSequenceEditorSubsystem.CloseLevelSequenceAsync` | `NOUVEAU` | Close the current sequence and wait for the editor world to tick. |
| `LevelSequenceEditorSubsystem.ConvertToCustomBinding` | `NOUVEAU` | Convert to a custom binding of the given binding type. Raises an error when the binding cannot be converted, i |
| `LevelSequenceEditorSubsystem.CopyBindingsToText` | `NOUVEAU` | Copy bindings of the focused sequence to the clipboard and return the text accepted by PasteBindingsFromText.  |
| `LevelSequenceEditorSubsystem.CopyFoldersToText` | `NOUVEAU` | Copy folders of the focused sequence to the clipboard and return all three text payloads. Raises when no Seque |
| `LevelSequenceEditorSubsystem.CopySectionsToText` | `NOUVEAU` | Copy sections to the clipboard and return the text accepted by PasteSectionsFromText. |
| `LevelSequenceEditorSubsystem.CopyTracksToText` | `NOUVEAU` | Copy tracks to the clipboard and return the text accepted by PasteTracksFromText. |
| `LevelSequenceEditorSubsystem.EmptyCurveEditorSelection` | `NOUVEAU` | Clear the active Curve Editor's selected keys. |
| `LevelSequenceEditorSubsystem.ExpandAllOutlinerNodes` | `NOUVEAU` | Expand or collapse every row that has a path, including rows whose path is ambiguous, returning the number upd |
| `LevelSequenceEditorSubsystem.FixActorReferences` | `NOUVEAU` | Tente de réparer automatiquement les références d'objes détruites dans la scène actuelle |
| `LevelSequenceEditorSubsystem.FocusLevelSequenceAsync` | `NOUVEAU` | Focus a sub-sequence and wait for its editor world evaluation. Fails for sub-sequences hidden from scripting i |
| `LevelSequenceEditorSubsystem.FocusParentSequenceAsync` | `NOUVEAU` | Focus the parent sequence and wait for its editor world evaluation. Fails when the parent is hidden from scrip |
| `LevelSequenceEditorSubsystem.ForceUpdateAsync` | `NOUVEAU` | Evaluate the current sequence and wait for bound skeletal meshes to refresh. |
| `LevelSequenceEditorSubsystem.GetBoundObjectsForBinding` | `NOUVEAU` | Resolve a binding in the active editor's focused sequence context. Cross-sequence bindings require unique inst |
| `LevelSequenceEditorSubsystem.GetCurveEditorChannelsWithSelectedKeys` | `NOUVEAU` | Return channel proxies containing selected Curve Editor keys. |
| `LevelSequenceEditorSubsystem.GetCurveEditorSelectedKeys` | `NOUVEAU` | Return selected key indices for a channel proxy in the active Curve Editor. |
| `LevelSequenceEditorSubsystem.GetCustomBindingObjects` | `NOUVEAU` | Dans le cas où le proxy de liaison donné contient des liaisons personnalisées, renvoyer une matrice des objets |
| `LevelSequenceEditorSubsystem.GetCustomBindingType` | `NOUVEAU` | Renvoyer le type personnalisé pour la liaison donnée ou nullptr pour les possédables |
| `LevelSequenceEditorSubsystem.GetCustomBindingsOfType` | `NOUVEAU` | Renvoyer toutes les liaisons dans la séquence du type personnalisé donné |
| `LevelSequenceEditorSubsystem.GetDeactivatedNodes` | `NOUVEAU` | Get Deactivated Nodes |
| `LevelSequenceEditorSubsystem.GetLockedNodes` | `NOUVEAU` | Get Locked Nodes |
| `LevelSequenceEditorSubsystem.GetMutedNodes` | `NOUVEAU` | Get Muted Nodes |
| `LevelSequenceEditorSubsystem.GetNodeLabel` | `NOUVEAU` | Get Node Label |
| `LevelSequenceEditorSubsystem.GetOutlinerChildren` | `NOUVEAU` | Get immediate children with a unique path, optionally matching a node type name. |
| `LevelSequenceEditorSubsystem.GetOutlinerNodes` | `NOUVEAU` | List addressable nodes in tree order, including their current labels and types. Nodes that share a path with a |
| `LevelSequenceEditorSubsystem.GetOutlinerPaths` | `NOUVEAU` | List the unique node paths in tree order; paths shared by several nodes are omitted. |
| `LevelSequenceEditorSubsystem.GetOutlinerSelection` | `NOUVEAU` | Get selected nodes that have a unique path. |
| `LevelSequenceEditorSubsystem.GetOutlinerTree` | `NOUVEAU` | Snapshot the whole hierarchy in tree order, with parent indices into the returned array. Entries whose path an |
| `LevelSequenceEditorSubsystem.GetPinnedNodes` | `NOUVEAU` | Get Pinned Nodes |
| `LevelSequenceEditorSubsystem.GetPreviewLanguage` | `NOUVEAU` | The culture this sequence previews localized assets in, or empty when its sections preview their unlocalized a |
| `LevelSequenceEditorSubsystem.GetSectionsForNodes` | `NOUVEAU` | Collect unique sections from these nodes and their descendants without changing selection. |
| `LevelSequenceEditorSubsystem.GetSoloedNodes` | `NOUVEAU` | Get Soloed Nodes |
| `LevelSequenceEditorSubsystem.IsCurveEditorOpen` | `NOUVEAU` | Report whether the active Sequencer's Curve Editor is open. |
| `LevelSequenceEditorSubsystem.IsCurveShown` | `NOUVEAU` | Report whether a channel's curve is displayed in the active Curve Editor. |
| `LevelSequenceEditorSubsystem.IsNodeExpanded` | `NOUVEAU` | Is Node Expanded |
| `LevelSequenceEditorSubsystem.IsNodeExpandedByPath` | `NOUVEAU` | Read expansion state; missing or ambiguous paths raise an error. |
| `LevelSequenceEditorSubsystem.OpenCurveEditor` | `NOUVEAU` | Open the Curve Editor for the active Sequencer. Requires an active Sequencer. |
| `LevelSequenceEditorSubsystem.OpenLevelSequenceAsync` | `NOUVEAU` | Open a sequence and wait for its first editor world evaluation. Fails for sequences hidden from scripting in t |
| `LevelSequenceEditorSubsystem.PasteBindingsFromText` | `NOUVEAU` | Paste bindings and return the new objects, raising a script error if nothing was pasted. Empty text uses the c |
| `LevelSequenceEditorSubsystem.PasteFoldersFromText` | `NOUVEAU` | Paste folders and return the new objects, raising a script error if nothing was pasted. Empty text uses the cl |
| `LevelSequenceEditorSubsystem.PasteSectionsFromText` | `NOUVEAU` | Paste sections and return the new objects, raising a script error if nothing was pasted. Empty text uses the c |
| `LevelSequenceEditorSubsystem.PasteTracksFromText` | `NOUVEAU` | Paste tracks and return the new objects, raising a script error if nothing was pasted. Empty text uses the cli |
| `LevelSequenceEditorSubsystem.PauseAsync` | `NOUVEAU` | Pause playback and wait for the stopped pose to evaluate. |
| `LevelSequenceEditorSubsystem.PlayAsync` | `NOUVEAU` | Start playback and wait for the editor world to evaluate. |
| `LevelSequenceEditorSubsystem.PlayToFrameAsync` | `NOUVEAU` | Play to a frame of the focused sequence, in its local display-rate time, and wait for the final pose. Fails if |
| `LevelSequenceEditorSubsystem.RebindComponent` | `NOUVEAU` | Relier la liaison du composant au composant demandé |
| `LevelSequenceEditorSubsystem.ReplaceBindingWithActors` | `NOUVEAU` | Remplace la liaison avec les acteurs donnés |
| `LevelSequenceEditorSubsystem.RestorePreAnimatedStateAsync` | `NOUVEAU` | Restore captured pre-animated state and wait for the editor world to tick. |
| `LevelSequenceEditorSubsystem.SelectCurveEditorKeys` | `NOUVEAU` | Add the specified key indices to the active Curve Editor selection. |
| `LevelSequenceEditorSubsystem.SetNodeDeactivated` | `NOUVEAU` | Set Node Deactivated |
| `LevelSequenceEditorSubsystem.SetNodeExpanded` | `NOUVEAU` | Set Node Expanded |
| `LevelSequenceEditorSubsystem.SetNodeLocked` | `NOUVEAU` | Set Node Locked |
| `LevelSequenceEditorSubsystem.SetNodeMuted` | `NOUVEAU` | Set Node Muted |
| `LevelSequenceEditorSubsystem.SetNodePinned` | `NOUVEAU` | Set Node Pinned |
| `LevelSequenceEditorSubsystem.SetNodeSolo` | `NOUVEAU` | Set Node Solo |
| `LevelSequenceEditorSubsystem.SetNodesExpandedByPath` | `NOUVEAU` | Expand or collapse paths atomically. Missing or ambiguous paths raise an error. |
| `LevelSequenceEditorSubsystem.SetOutlinerSelection` | `NOUVEAU` | Clears selection when Nodes is empty. All handles must resolve before selection changes. |
| `LevelSequenceEditorSubsystem.SetPlayheadFrameAsync` | `NOUVEAU` | Move the global playhead to a frame of the root sequence, in its display rate, after pending structure changes |
| `LevelSequenceEditorSubsystem.SetPreviewLanguage` | `NOUVEAU` | Set the culture, such as "fr", whose localized sounds and animations this sequence's own sections preview in t |
| `LevelSequenceEditorSubsystem.ShowCurve` | `NOUVEAU` | Show or hide a channel's curve in the active Curve Editor. |
| `LevelSequenceEditorSubsystem.WaitForEvaluationAsync` | `NOUVEAU` | Wait for a complete editor world tick after this call. TimeoutSeconds must be positive. |
| `LevelToolset.AddActorsToDataLayer` | `NOUVEAU` | Ajouter des acteurs à une couche de données et créer son instance dans le monde actuel si elle n'en possède pa |
| `LevelToolset.CreateDataLayerAsset` | `NOUVEAU` | Creates a new Data Layer asset in the content browser.  A Data Layer asset is reusable across levels; assign i |
| `LevelToolset.CreateLevel` | `NOUVEAU` | Créer une ressource de niveau vide et l'ouvrir dans l'éditeur. |
| `LevelToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux packs de ressources de scène, chacun étant censé contenir |
| `LevelToolset.FindActors` | `NOUVEAU` | Searches the scene for actors that match specific criteria. Actors removed from the scene are not returned, ev |
| `LevelToolset.GetActorAssetPath` | `NOUVEAU` | Renvoyer le chemin de contenu qui identifie cet acteur sur le disque. |
| `LevelToolset.GetActorsInDataLayer` | `NOUVEAU` | Renvoyer les descripteurs pour les acteurs chargés attribués à une couche de données |
| `LevelToolset.GetActorsInFolder` | `NOUVEAU` | Returns descriptors for the actors in the specified outliner folder. |
| `LevelToolset.GetCollisionChannels` | `NOUVEAU` | Returns all available collision channels, for use in collision-based actor searches. |
| `LevelToolset.GetDataLayers` | `NOUVEAU` | Renvoyer les instances de couches de données du monde actuel. |
| `LevelToolset.GetFolders` | `NOUVEAU` | Returns all folders currently in use in the outliner, including those inside level instances.  Includes all in |
| `LevelToolset.IsActorHidden` | `NOUVEAU` | Indiquer si l'acteur est masqué dans le hublot de l'éditeur et dans l'organiseur. |
| `LevelToolset.LoadActors` | `NOUVEAU` | Charger les acteurs décrits par les descripteurs donnés dans l'éditeur et les renvoyer. |
| `LevelToolset.LoadLevel` | `NOUVEAU` | Loads a level in the editor, closing the current one. |
| `LevelToolset.TraceWorld` | `NOUVEAU` | Tracer une ligne à travers le monde et renvoyer la distance à la première collision. |
| `LevelToolset.UnloadActors` | `NOUVEAU` | Décharger les acteurs World Partition précédemment chargés de l'éditeur. |
| `MVVMToolset.GetWidgetViewConfig` | `INCONNU` | Renvoyer la configuration de la vue MVVM. |
| `MVVMToolset.ListBindableWidgetProperties` | `INCONNU` | Répertorier les chemins de propriétés pouvant être liés sur un widget (candidats comme source/destination de l |
| `MVVMToolset.ListBindingConversionOptions` | `NOUVEAU` | Reports whether SourcePropertyPath and DestinationPropertyPath bind directly, and/or which conversion function |
| `MVVMToolset.ListClassBindableFields` | `NOUVEAU` | Lists every field on TargetClass valid as an MVVM binding source or destination. |
| `MVVMToolset.ListConversionFunctions` | `INCONNU` | Répertorier les fonctions de conversion disponibles pour un blueprint de widget qui lient une propriété source |
| `MVVMToolset.ListPropertyPathBindableFields` | `NOUVEAU` | Resolves PropertyPath against Context and describes that single field. Unlike ListClassBindableFields, this do |
| `MVVMToolset.ListViewConditions` | `NOUVEAU` | Répertorier toutes les conditions dans la vue du blueprint de widget. |
| `MVVMToolset.ListViewModels` | `VERIFIE` | Répertorier tous les ViewModel sous le chemin de recherche |
| `MVVMToolset.ListWidgetViewBindings` | `INCONNU` | Répertorier toutes les liaisons de vue du WidgetBlueprint (y compris les fonctions de conversion possibles). |
| `MVVMToolset.ListWidgetViewEventBindings` | `NOUVEAU` | Répertorier toutes les liaisons d'événements actuellement configurées dans la vue du WidgetBlueprint, ainsi qu |
| `MVVMToolset.ListWidgetViewEvents` | `INCONNU` | Répertoriez les propriétés d'événement disponibles pour un WidgetBlueprint (c'est-à-dire un délégué de multidi |
| `MVVMToolset.ListWidgetViewModels` | `INCONNU` | Répertorier tous les modèles de vue utilisés par un blueprint de widget |
| `MVVMToolset.SetWidgetViewBindingEnabled` | `NOUVEAU` | Modifier les indicateurs d'activation et de compilation d'une liaison de vue de widget existante. |
| `MeshPartitionToolsetSubsystem.GetModifiersAffectingBounds` | `NOUVEAU` | Returns the list of loaded modifiers affecting the supplied world-space bounds, including base modifiers and c |
| `MetaHumanAnimatorIdentityTools.AddIdentityTeethPose` | `NOUVEAU` | Add a Teeth pose to an existing MetaHuman Identity, enabling teeth frame tracking and teeth fitting.  WORKFLOW |
| `MetaHumanAnimatorIdentityTools.ConformIdentityFace` | `NOUVEAU` | Résoudre le visage de l’identité MetaHuman en ajustant le maillage modèle aux images neutres suivies.  La réso |
| `MetaHumanAnimatorIdentityTools.CreateIdentityFromFootage` | `NOUVEAU` | Create a MetaHuman Identity from footage by creating a new Identity asset with its Face component and Neutral  |
| `MetaHumanAnimatorIdentityTools.FitIdentityTeeth` | `NOUVEAU` | Ajuster les dents d’une identité MetaHuman squelettisée pour produire son ADN final. FLUX DE TRAVAIL : cette f |
| `MetaHumanAnimatorIdentityTools.GenerateIdentityRig` | `NOUVEAU` | Générer le squelette facial pour une identité MetaHuman conformée à l’aide du service cloud AutoRig.  Ce verbe |
| `MetaHumanAnimatorIdentityTools.InspectIdentity` | `NOUVEAU` | Signaler où se trouve une identité MetaHuman existante dans le pipeline sans la modifier. FLUX DE TRAVAIL : ap |
| `MetaHumanAnimatorIdentityTools.PrepareIdentityForPerformance` | `NOUVEAU` | Train the predictive solvers a rigged MetaHuman Identity needs before it can drive a MetaHuman Performance. WO |
| `MetaHumanAnimatorIdentityTools.PromoteAndTrackFrame` | `NOUVEAU` | Promote one footage frame on an existing MetaHuman Identity and track its facial contours so the frame can con |
| `MovieSceneBindingExtensions.AddTrack` | `NOUVEAU` | Ajoutez une nouvelle piste à la liaison spécifiée |
| `MovieSceneBindingExtensions.FindTracksByType` | `NOUVEAU` | Trouvez toutes les pistes dans une liaison donnée du type spécifié |
| `MovieSceneBindingExtensions.GetChildPossessables` | `NOUVEAU` | Get all the children of this binding. Actor bindings can own child possessable bindings for their components ( |
| `MovieSceneBindingExtensions.GetDisplayName` | `NOUVEAU` | Obtenez le nom de la liaison |
| `MovieSceneBindingExtensions.GetTracks` | `NOUVEAU` | Obtenez toutes les pistes stockées dans cette liaison |
| `MovieSceneBindingExtensions.IsValid` | `NOUVEAU` | Vérifiez si la liaison spécifiée est valide |
| `MovieSceneBindingExtensions.SetDisplayName` | `NOUVEAU` | Définissez le nom de cette liaison |
| `MovieSceneBindingTagExtensions.GetAllBindingTags` | `NOUVEAU` | Obtenir tous les noms de balises enregistrés sur le MovieScene de la séquence. |
| `MovieSceneBindingTagExtensions.GetBindingTags` | `NOUVEAU` | Obtenir toutes les balises actuellement attachées à cette liaison spécifique. |
| `MovieSceneBindingTagExtensions.TagBinding` | `NOUVEAU` | Attacher une balise à la liaison donnée. Si le nom de la balise n'a pas été vu avant, il est automatiquement e |
| `MovieSceneBindingTagExtensions.UntagBinding` | `NOUVEAU` | Remove a tag from the given binding. Removing its last association also unregisters the tag. No-op if the bind |
| `MovieSceneConditionExtensions.ClearSectionCondition` | `NOUVEAU` | Supprimer la condition de cette section |
| `MovieSceneConditionExtensions.ClearTrackCondition` | `NOUVEAU` | Supprimer la condition de niveau de piste |
| `MovieSceneConditionExtensions.ClearTrackRowCondition` | `NOUVEAU` | Remove the condition from a specific track row. A row without metadata is left unchanged. |
| `MovieSceneConditionExtensions.GetSectionCondition` | `NOUVEAU` | Obtenir la condition sur cette section ou nullptr si aucun n'est défini |
| `MovieSceneConditionExtensions.GetTrackCondition` | `NOUVEAU` | Obtenir la condition au niveau de la piste ou nullptr si aucune n'est définie |
| `MovieSceneConditionExtensions.GetTrackRowCondition` | `NOUVEAU` | Get the condition on a specific track row, or nullptr if none is set or the row has no metadata. |
| `MovieSceneConditionExtensions.SetSectionCondition` | `NOUVEAU` | Set a condition on this section by creating a new instance of the given class. Passing a null class clears the |
| `MovieSceneConditionExtensions.SetTrackCondition` | `NOUVEAU` | Set a track-level condition by creating a new instance of the given class. Passing a null class clears the con |
| `MovieSceneConditionExtensions.SetTrackRowCondition` | `NOUVEAU` | Set a condition on a specific track row by creating a new instance of the given class. Passing a null class cl |
| `MovieSceneDoubleVectorTrackExtensions.GetNumChannelsUsed` | `NOUVEAU` | Obtenez le nombre de canaux utilisés pour cette piste |
| `MovieSceneDoubleVectorTrackExtensions.SetNumChannelsUsed` | `NOUVEAU` | Set the number of channels used for this track |
| `MovieSceneEventTrackExtensions.AddEventRepeaterSection` | `NOUVEAU` | Créez une nouvelle section répétitrice d'événements pour la piste donnée |
| `MovieSceneEventTrackExtensions.AddEventTriggerSection` | `NOUVEAU` | Créez une nouvelle section de déclenchement d'événement pour la piste donnée |
| `MovieSceneFloatVectorTrackExtensions.GetNumChannelsUsed` | `NOUVEAU` | Obtenez le nombre de canaux utilisés pour cette piste |
| `MovieSceneFloatVectorTrackExtensions.SetNumChannelsUsed` | `NOUVEAU` | Set the number of channels used for this track |
| `MovieSceneFolderExtensions.AddChildFolder` | `NOUVEAU` | Add a child folder to the target folder. The child must belong to the target folder's movie scene. |
| `MovieSceneFolderExtensions.AddChildObjectBinding` | `NOUVEAU` | Add a guid for an object binding to this folder |
| `MovieSceneFolderExtensions.AddChildTrack` | `NOUVEAU` | Add a track to this folder. The track must belong to the folder's movie scene. |
| `MovieSceneFolderExtensions.GetChildFolders` | `NOUVEAU` | Obtenez les dossiers enfants d'un dossier donné |
| `MovieSceneFolderExtensions.GetChildObjectBindings` | `NOUVEAU` | Obtenez les liaisons d'objets contenues dans ce dossier |
| `MovieSceneFolderExtensions.GetChildTracks` | `NOUVEAU` | Obtenir les pistes contenues dans ce dossier |
| `MovieSceneFolderExtensions.GetFolderColor` | `NOUVEAU` | Obtenez la couleur d'affichage du dossier donné |
| `MovieSceneFolderExtensions.GetFolderName` | `NOUVEAU` | Obtenez le nom d'affichage du dossier donné |
| `MovieSceneFolderExtensions.SetFolderColor` | `NOUVEAU` | Définissez la couleur d'affichage du dossier donné |
| `MovieSceneFolderExtensions.SetFolderName` | `NOUVEAU` | Définissez le nom du dossier donné |
| `MovieScenePropertyTrackExtensions.SetByteTrackEnum` | `NOUVEAU` | Définit l'enum de cette piste d'octet |
| `MovieScenePropertyTrackExtensions.SetPropertyNameAndPath` | `NOUVEAU` | Définissez le nom et le chemin de la propriété de cette piste |
| `MovieSceneSectionEasingExtensions.GetEaseInDuration` | `NOUVEAU` | Get the effective ease-in duration in tick-resolution frames (not display-rate frames), considering manual ove |
| `MovieSceneSectionEasingExtensions.GetEaseOutDuration` | `NOUVEAU` | Get the effective ease-out duration in tick-resolution frames (not display-rate frames), considering manual ov |
| `MovieSceneSectionEasingExtensions.SetEaseInDuration` | `NOUVEAU` | Set manual ease-in duration in tick-resolution frames (not display-rate frames), enabling the manual override |
| `MovieSceneSectionEasingExtensions.SetEaseOutDuration` | `NOUVEAU` | Set manual ease-out duration in tick-resolution frames (not display-rate frames), enabling the manual override |
| `MovieSceneSectionExtensions.AddBoolKey` | `NOUVEAU` | Add a bool key to the unique matching bool channel, including an unnamed one. Replaces a key already at Frame. |
| `MovieSceneSectionExtensions.AddDoubleKey` | `NOUVEAU` | Add a double key and return its identity. InTime is in display-rate frames unless TimeUnit is TickResolution.  |
| `MovieSceneSectionExtensions.AddFloatKey` | `NOUVEAU` | Add a float key and return its identity. InTime is in display-rate frames unless TimeUnit is TickResolution. S |
| `MovieSceneSectionExtensions.AddIntegerKey` | `NOUVEAU` | Add an integer key to the unique matching integer channel, including an unnamed one. Replaces a key already at |
| `MovieSceneSectionExtensions.AddStringKey` | `NOUVEAU` | Add a string key to the unique matching string channel, including an unnamed one. Replaces a key already at Fr |
| `MovieSceneSectionExtensions.EvaluateChannelKeys` | `NOUVEAU` | Sample once per owning-sequence display frame in [StartFrame, EndFrame). Supports float, double, bool (0/1), i |
| `MovieSceneSectionExtensions.GetBlendType` | `NOUVEAU` | Return the section's optional blend type, including whether it is set. |
| `MovieSceneSectionExtensions.GetChannelKeys` | `NOUVEAU` | Snapshot keys as JSON with display frame, subframe, value, index and numeric interpolation. Binding IDs use ex |
| `MovieSceneSectionExtensions.GetChannelKeysByIndex` | `NOUVEAU` | Snapshot requested key indices in order. Missing indices have null frame and value. |
| `MovieSceneSectionExtensions.GetChannelNames` | `NOUVEAU` | Get all scripting channel names, including NAME_None for unnamed channels. |
| `MovieSceneSectionExtensions.GetCompletionMode` | `NOUVEAU` | Return how the section's animated state is handled after evaluation. |
| `MovieSceneSectionExtensions.GetDoubleDefault` | `NOUVEAU` | Get the double default; use HasDefault to distinguish an absent default. |
| `MovieSceneSectionExtensions.GetDoubleKeyValue` | `NOUVEAU` | Read a live double key at double precision. |
| `MovieSceneSectionExtensions.GetEndFrame` | `NOUVEAU` | Get the exclusive end in display-rate frames, rounded down. Raises a script error and returns -1 when unbounde |
| `MovieSceneSectionExtensions.GetFloatDefault` | `NOUVEAU` | Get the float default; use HasDefault to distinguish an absent default. |
| `MovieSceneSectionExtensions.GetFloatKeyValue` | `NOUVEAU` | Read a live float key's value. |
| `MovieSceneSectionExtensions.GetKeyTime` | `NOUVEAU` | Return a live key's time in display-rate frames by default, or in tick-resolution frames. |
| `MovieSceneSectionExtensions.GetKeys` | `NOUVEAU` | Return all keys, including keys outside the section range. |
| `MovieSceneSectionExtensions.GetNumericChannels` | `NOUVEAU` | Get the section's float channels followed by its double channels. Raises and returns an empty array when any c |
| `MovieSceneSectionExtensions.GetPostRollFrames` | `NOUVEAU` | Return the section's post-roll in tick-resolution frames. |
| `MovieSceneSectionExtensions.GetPreRollFrames` | `NOUVEAU` | Return the section's pre-roll in tick-resolution frames. |
| `MovieSceneSectionExtensions.GetSectionRowIndex` | `NOUVEAU` | Get the zero-based track row. |
| `MovieSceneSectionExtensions.GetStartFrame` | `NOUVEAU` | Get the inclusive start in display-rate frames, rounded down. Raises a script error and returns -1 when unboun |
| `MovieSceneSectionExtensions.HasDefault` | `NOUVEAU` | Whether this channel has a default value. |
| `MovieSceneSectionExtensions.HasEndFrame` | `NOUVEAU` | Dispose d'un cadre final |
| `MovieSceneSectionExtensions.HasStartFrame` | `NOUVEAU` | Dispose d'un cadre de début |
| `MovieSceneSectionExtensions.IsDeactivated` | `NOUVEAU` | Déterminer si cette section est ignorée lors de l'évaluation parce qu'elle est inactive, ou parce que sa ligne |
| `MovieSceneSectionExtensions.SetBlendType` | `NOUVEAU` | Set a blend type supported by the section's track. |
| `MovieSceneSectionExtensions.SetCompletionMode` | `NOUVEAU` | Set how the section's animated state is handled after evaluation. |
| `MovieSceneSectionExtensions.SetDoubleDefault` | `NOUVEAU` | Set the double channel default value. |
| `MovieSceneSectionExtensions.SetDoubleKeyValue` | `NOUVEAU` | Set a live double key's value at double precision. |
| `MovieSceneSectionExtensions.SetEndFrameBounded` | `NOUVEAU` | Set end frame bounded |
| `MovieSceneSectionExtensions.SetFloatDefault` | `NOUVEAU` | Set the float channel default value. |
| `MovieSceneSectionExtensions.SetFloatKeyValue` | `NOUVEAU` | Set a live float key's value. |
| `MovieSceneSectionExtensions.SetKeyTime` | `NOUVEAU` | Move a live key to NewFrameNumber. SubFrame is clamped to [0, 1) and ignored for tick-resolution frames. |
| `MovieSceneSectionExtensions.SetPostRollFrames` | `NOUVEAU` | Set non-negative post-roll in tick-resolution frames. |
| `MovieSceneSectionExtensions.SetPreRollFrames` | `NOUVEAU` | Set non-negative pre-roll in tick-resolution frames. |
| `MovieSceneSectionExtensions.SetRange` | `NOUVEAU` | Set range |
| `MovieSceneSectionExtensions.SetSectionRowIndex` | `NOUVEAU` | Set the zero-based track row. A negative row is invalid. |
| `MovieSceneSectionExtensions.SetSkeletalAnimation` | `NOUVEAU` | Assign an animation asset by content path to a skeletal animation section. |
| `MovieSceneSectionExtensions.SetStartFrameBounded` | `NOUVEAU` | Set start frame bounded |
| `MovieSceneSequenceExtensions.AddMarkedFrameRangeToSequence` | `NOUVEAU` | Adds a mark or mark range at the given start and end frames with default settings (StartFrame == EndFrame is a |
| `MovieSceneSequenceExtensions.AddRootFolderToSequence` | `NOUVEAU` | Ajoutez un dossier racine à la séquence donnée |
| `MovieSceneSequenceExtensions.AddTrack` | `NOUVEAU` | Add a sequence-level track of the specified concrete type. Camera-cut tracks occupy the sequence's dedicated c |
| `MovieSceneSequenceExtensions.FindBindingByName` | `NOUVEAU` | Find a binding by its exact internal possessable or spawnable name, which can differ from the binding's displa |
| `MovieSceneSequenceExtensions.FindBindingByTag` | `NOUVEAU` | Find the first binding ID stored under a tag, or an invalid ID when absent. |
| `MovieSceneSequenceExtensions.FindBindingsByTag` | `NOUVEAU` | Copy all binding IDs stored under a tag. |
| `MovieSceneSequenceExtensions.FindMarkedFrameByLabel` | `NOUVEAU` | Find the user mark or mark range by label  @InLabel The label to the user mark or mark range to find |
| `MovieSceneSequenceExtensions.GetBindingID` | `NOUVEAU` | Obtenez l'identifiant de liaison pour une liaison dans une séquence. Note: : Le lien résultant n'est valable q |
| `MovieSceneSequenceExtensions.GetBindings` | `NOUVEAU` | Obtenez toutes les liaisons dans cette séquence |
| `MovieSceneSequenceExtensions.GetClockSource` | `NOUVEAU` | Obtenez la source d'horloge pour cette séquence |
| `MovieSceneSequenceExtensions.GetDisplayRate` | `NOUVEAU` | Obtient le taux d'affichage de cette séquence |
| `MovieSceneSequenceExtensions.GetEvaluationType` | `NOUVEAU` | Obtenez le type d'évaluation pour cette séquence |
| `MovieSceneSequenceExtensions.GetMarkedFramesFromSequence` | `NOUVEAU` | Get the marks and mark ranges for this sequence |
| `MovieSceneSequenceExtensions.GetPlaybackEnd` | `NOUVEAU` | Obtenez la fin de la lecture de cette séquence en résolution de taux d'affichage |
| `MovieSceneSequenceExtensions.GetPlaybackStart` | `NOUVEAU` | Obtenez le début de la lecture de cette séquence en résolution du taux d'affichage |
| `MovieSceneSequenceExtensions.GetPortableBindingID` | `NOUVEAU` | Obtenir un identifiant de liaison portable pour une liaison qui réside dans une séquence différente de celle o |
| `MovieSceneSequenceExtensions.GetRootFoldersInSequence` | `NOUVEAU` | Obtenez les dossiers racines dans la séquence donnée |
| `MovieSceneSequenceExtensions.GetTickResolution` | `NOUVEAU` | Obtient la résolution tick de cette séquence |
| `MovieSceneSequenceExtensions.GetTracks` | `NOUVEAU` | Get the sequence's root tracks, including its camera-cut track. Tracks attached to object bindings are not inc |
| `MovieSceneSequenceExtensions.GetViewRangeEnd` | `NOUVEAU` | Obtenez la fin de la plage de vue de la séquence en secondes |
| `MovieSceneSequenceExtensions.GetViewRangeStart` | `NOUVEAU` | Obtenez le début de la plage de vue de la séquence en secondes |
| `MovieSceneSequenceExtensions.GetWorkRangeEnd` | `NOUVEAU` | Obtenez la fin de la plage de vue de la séquence en secondes |
| `MovieSceneSequenceExtensions.GetWorkRangeStart` | `NOUVEAU` | Obtenez le début de la plage de travail de la séquence en secondes |
| `MovieSceneSequenceExtensions.IsPlaybackRangeLocked` | `NOUVEAU` | * Plage de lecture verrouillée * * |
| `MovieSceneSequenceExtensions.SetClockSource` | `NOUVEAU` | Définissez la source d'horloge pour cette séquence |
| `MovieSceneSequenceExtensions.SetDisplayRate` | `NOUVEAU` | Définit le taux d'affichage de cette séquence |
| `MovieSceneSequenceExtensions.SetEvaluationType` | `NOUVEAU` | Définissez le type d'évaluation pour cette séquence |
| `MovieSceneSequenceExtensions.SetPlaybackEnd` | `NOUVEAU` | Définissez la fin de la lecture de cette séquence |
| `MovieSceneSequenceExtensions.SetPlaybackRange` | `NOUVEAU` | Set both playback bounds atomically in display-rate frames. The start is inclusive and the end is exclusive; a |
| `MovieSceneSequenceExtensions.SetPlaybackRangeLocked` | `NOUVEAU` | Définir le verrouillage de la plage de lecture  @bInLocked Verrouillage ou non de la plage de lecture de la sc |
| `MovieSceneSequenceExtensions.SetPlaybackStart` | `NOUVEAU` | Définissez le début de la lecture de cette séquence |
| `MovieSceneSequenceExtensions.SetTickResolution` | `NOUVEAU` | Définit la résolution de cette séquence et migre les temps de trame. |
| `MovieSceneSequenceExtensions.SetViewRange` | `NOUVEAU` | Set both view range bounds atomically in seconds. Requires finite bounds with start before end. |
| `MovieSceneSequenceExtensions.SetWorkRange` | `NOUVEAU` | Set both work range bounds atomically in seconds. Requires finite bounds with start before end. |
| `MovieSceneTrackExtensions.AddSection` | `NOUVEAU` | Add a new section to this track |
| `MovieSceneTrackExtensions.GetDisplayName` | `NOUVEAU` | Obtenez le nom d'affichage de cette piste |
| `MovieSceneTrackExtensions.GetSectionToKey` | `NOUVEAU` | Obtenez la section à la clé pour cette piste |
| `MovieSceneTrackExtensions.GetSections` | `NOUVEAU` | Access all this track's sections |
| `MovieSceneTrackExtensions.IsDeactivated` | `NOUVEAU` | Déterminer si cette piste a été désactivée, c'est-à-dire l'état enregistré avec la ressource. Les réglages loc |
| `MovieSceneTrackExtensions.IsRowDeactivated` | `NOUVEAU` | Déterminer si une ligne de cette piste a été désactivée, c'est-à-dire l'état enregistré avec la ressource. Les |
| `MovieSceneTrackExtensions.SetDisplayName` | `NOUVEAU` | Définissez le nom d'affichage de cette piste |
| `ObjectToolset.GetClass` | `NOUVEAU` | Renvoyer la classe d'un objet Unreal, en résolvant un blueprint en sa classe générée et en renvoyant une class |
| `ObjectToolset.GetProperties` | `NOUVEAU` | Renvoyer les valeurs d'une ou plusieurs propriétés d'un objet. |
| `ObjectToolset.GetPropertySchema` | `NOUVEAU` | Returns a JSON Schema of the properties on an object, with each property's type and description. Much larger t |
| `ObjectToolset.ListProperties` | `NOUVEAU` | Returns the property names on an object as dotted paths relative to Root, one element per property MaxDepth re |
| `ObjectToolset.ResetProperties` | `NOUVEAU` | Réinitialiser une ou plusieurs propriétés d'un objet à leurs valeurs par défaut en supprimant tous les remplac |
| `ObjectToolset.SearchSubclasses` | `NOUVEAU` | Rechercher toutes les sous-classes d'une classe donnée. |
| `ObjectToolset.SetProperties` | `NOUVEAU` | Sets the values of properties on an object. |
| `RigMapperAuthoringSubsystem.GetProposal` | `NOUVEAU` | The reviewed proposal as structured data: inputs, the features to add (weights, ranges, SDK keys) and which fe |
| `RigMapperAuthoringSubsystem.ListChannels` | `NOUVEAU` | Channels of one configured rig. |
| `RigMapperDefinitionService.GetDocument` | `NOUVEAU` | Current document state: whether an editor graph holds unapplied changes, the editor is open, the package is di |
| `RigMapperDefinitionService.ListDefinitions` | `NOUVEAU` | Asset-registry listing of URigMapperDefinition assets (exact class, including subclasses). Never loads package |
| `RigMapperDefinitionService.ListNodes` | `NOUVEAU` | Nodes of the current document: editor-graph nodes (with Guids, positions and links) when a graph exists, other |
| `RigMapperDefinitionService.ListRigChannels` | `NOUVEAU` | The channels a skeletal mesh exposes for Input and Output nodes, the same list the Populate Inputs/Outputs pic |
| `RigMapperGraphService.GetFocusState` | `NOUVEAU` | Whether the open editor is in Focus Connected Nodes mode (see FocusNode), and the nodes it shows. |
| `RigMapperGraphService.GetPreviewState` | `NOUVEAU` | Playback, isolate, setup warning and last evaluation statistics of the open definition editor's live preview. |
| `RigMapperGraphService.GetSelectedNodes` | `NOUVEAU` | Names of the RigMapper nodes selected in the open definition editor; comment boxes are omitted. Does not chang |
| `RigMapperGraphService.ListComments` | `NOUVEAU` | Every comment box of the definition's graph, with text, bounds and enclosed nodes: those wholly inside the box |
| `SceneGraphEditorSubsystem.AddComponent` | `NOUVEAU` | Attach a component to a Verse entity. |
| `SceneGraphEditorSubsystem.ApplyPrefabEdits` | `NOUVEAU` | Recompile a prefab so that edits to its contents reach its already-placed instances. Not undoable, and does no |
| `SceneGraphEditorSubsystem.BreakPrefabInstance` | `NOUVEAU` | Detach a placed prefab instance from its prefab, leaving a plain entity with the same contents. Later edits to |
| `SceneGraphEditorSubsystem.CreateEntity` | `NOUVEAU` | Create a Verse entity in the current editor scene. |
| `SceneGraphEditorSubsystem.CreatePrefab` | `NOUVEAU` | Create an empty Verse prefab asset. |
| `SceneGraphEditorSubsystem.CreatePrefabFromEntities` | `NOUVEAU` | Create a Verse prefab asset out of entities already placed in the scene. The entities move into the prefab and |
| `SceneGraphEditorSubsystem.DescribeArchetypeChain` | `NOUVEAU` | Follows one loaded object's archetype chain: the object, the template it was instanced from, that template's a |
| `SceneGraphEditorSubsystem.DescribeArchetypeGraph` | `NOUVEAU` | The archetype chains of every entity under a root, and of their components and owned subobjects when asked, wi |
| `SceneGraphEditorSubsystem.DescribePrefab` | `NOUVEAU` | Describes a prefab asset: its inheritance chain, its entity tree with each entity's origin (authored here, inh |
| `SceneGraphEditorSubsystem.DescribePrefabPackingContext` | `NOUVEAU` | What depends on a prefab, as evidence for how to pack it: the prefabs deriving from it and the packages refere |
| `SceneGraphEditorSubsystem.DescribeWorld` | `NOUVEAU` | Walks the entities placed in the loaded levels, in the same entity encoding DescribePrefab uses. With override |
| `SceneGraphEditorSubsystem.GetComponents` | `NOUVEAU` | List the components attached to a Verse entity. |
| `SceneGraphEditorSubsystem.GetEntityBounds` | `NOUVEAU` | Get the axis-aligned bounds of a Verse entity from every component of it that reports bounds, and from its des |
| `SceneGraphEditorSubsystem.GetEntityTransform` | `NOUVEAU` | Get a Verse entity's world transform. |
| `SceneGraphEditorSubsystem.GetPrefab` | `NOUVEAU` | Read a prefab asset's handles, to edit its contents or place an instance of it. |
| `SceneGraphEditorSubsystem.GetPrefabForEntity` | `NOUVEAU` | Find the prefab an entity comes from. The entity can be a placed instance, an entity inherited from one, or pa |
| `SceneGraphEditorSubsystem.GetPrefabOverrides` | `NOUVEAU` | List a placed prefab instance's local changes: what differs between it and its prefab, as the details panel sh |
| `SceneGraphEditorSubsystem.ListComponentClasses` | `NOUVEAU` | List the concrete Verse component classes that can be attached (verse::component subclasses), optionally filte |
| `SceneGraphEditorSubsystem.ListEntities` | `NOUVEAU` | List Verse entities in the current editor scene, optionally scoped and filtered. |
| `SceneGraphEditorSubsystem.ListEntityClasses` | `NOUVEAU` | List the concrete Verse entity classes that can be instantiated (verse::entity subclasses), optionally filtere |
| `SceneGraphEditorSubsystem.ListPrefabs` | `NOUVEAU` | Lists entity prefab assets known to the asset registry, without loading them. |
| `SceneGraphEditorSubsystem.ReparentEntity` | `NOUVEAU` | Move a Verse entity under a different parent, keeping its identity and world transform. |
| `SceneGraphEditorSubsystem.ReplaceEntity` | `NOUVEAU` | Replace a placed entity with a fresh instance of another entity class or prefab under the same parent, keeping |
| `SceneGraphEditorSubsystem.ResetPrefabInstance` | `NOUVEAU` | Discard a placed prefab instance's local changes, restoring it to the prefab's own layout. Entities and compon |
| `SceneGraphEditorSubsystem.SetEntityTransform` | `NOUVEAU` | Set a Verse entity's world transform (adds a transform component if it has none). |
| `SequencerToolsFunctionLibrary.GetAnimSequenceLinkFromLevelSequence` | `NOUVEAU` | Get the links to the anim sequences if they exist on this level sequence |
| `SequencerToolsFunctionLibrary.GetLevelSequenceLinkFromAnimSequence` | `NOUVEAU` | Get the link to the level sequence if it exists on this anim sequence |
| `UMGDebuggerSubsystem.GetWidgetLifetimeEvents` | `NOUVEAU` | Returns captured widget lifetime events, newest first. |
| `ValkyrieProject.GetInfo` | `NOUVEAU` | Returns the names and locations of the project, and whether it is open |
| `ValkyrieProject.GetReferencedContent` | `NOUVEAU` | Returns the content the project references, from its project file, whether or not the project is open |
| `ValkyrieProject.GetReferencedContentReferencers` | `NOUVEAU` | List the saved project assets that reference assets of referenced content, which RemoveReferencedContent would |
| `ValkyrieProjectManager.GetAllProjects` | `NOUVEAU` | Get all known projects, regardless of whether they are open or not. Known projects are the ones the editor rea |
| `ValkyrieProjectManager.GetMainOpenedProject` | `NOUVEAU` | Returns the main opened project, or null when no project is open |
| `ValkyrieProjectManager.GetPreferredProjectFileExtension` | `NOUVEAU` | Get the file extension, with its dot, that new project files are created with. Project files with another exte |
| `ValkyrieProjectManager.GetProject` | `NOUVEAU` | Returns the project of a project file, reading the file when the editor does not know the project yet. |
| `ValkyrieProjectManager.ListOpenedProjects` | `NOUVEAU` | Returns all opened projects: the main project and the projects open alongside it, such as the source projects  |
| `WidgetAnimationToolset.FindWidgetAnimation` | `INCONNU` | Trouver une animation par nom interne. Renvoyer des informations vides (Animation == nullptr) lorsqu'il n'est  |
| `WidgetAnimationToolset.GetWidgetAnimationBindings` | `INCONNU` | Obtenir toutes les liaisons sur une animation de widget en tant qu'entrées FMovieSceneBindingProxy |
| `WidgetAnimationToolset.ListWidgetAnimations` | `INCONNU` | Lister toutes les animations sur un blueprint de widget |
| `WidgetBlueprintEditorSubsystem.CompileWidgetBlueprint` | `NOUVEAU` | Compiles a widget blueprint. Returns false with error details if compilation fails. Errors include missing Bin |
| `WidgetBlueprintEditorSubsystem.CreateWidgetBlueprint` | `NOUVEAU` | Creates a new Widget Blueprint asset. Returns the blueprint or nullptr on failure. |
| `WidgetBlueprintEditorSubsystem.GetContainerWidgetNavigationDoc` | `NOUVEAU` | Returns navigation/focus documentation for a container widget class - both layout panels (UScrollBox, UVertica |
| `WidgetBlueprintEditorSubsystem.GetNamedSlots` | `NOUVEAU` | Returns available named slots and their content, if any (separate from tree hierarchy). |
| `WidgetBlueprintEditorSubsystem.GetWidgetClassInfo` | `NOUVEAU` | Returns the Category, Description, and panel flag for a single widget class. Returns an empty entry if WidgetC |
| `WidgetBlueprintEditorSubsystem.GetWidgets` | `NOUVEAU` | Returns blueprint info and all widgets in depth-first order. Children within each parent are in their panel sl |
| `WidgetBlueprintEditorSubsystem.ListWidgetBlueprints` | `NOUVEAU` | Lists widget blueprints in a content folder. |
| `WidgetBlueprintEditorSubsystem.ListWidgetClasses` | `NOUVEAU` | Lists available widget classes, optionally filtered by name substring. |
| `WidgetBlueprintEditorSubsystem.ReplaceWidgetWithChild` | `NOUVEAU` | Replaces a panel widget with its first child, removing the panel from the tree. The widget to replace must be  |
| `WidgetBlueprintEditorSubsystem.ReplaceWidgetWithNamedSlot` | `NOUVEAU` | Replaces a host widget with the content of one of its named slots. The host must implement INamedSlotInterface |
| `WidgetBlueprintEditorSubsystem.ReplaceWidgetWithTemplate` | `NOUVEAU` | Replaces a widget instance in the blueprint's widget tree with a new instance created from a different templat |
| `WidgetFinderSubsystem.GetQuerySyntax` | `NOUVEAU` | Retrieve the complete query grammar and every field a match can return. Works with the service stopped. Call t |
| `WidgetStaticAnalysisToolset.GetViewModelConnectionMap` | `NOUVEAU` | Rechercher inversement chaque blueprint de widget dont la vue MVVM fait référence à ViewModelClass, et renvoye |
| `WidgetStaticAnalysisToolset.GetWidgetConnectionMap` | `NOUVEAU` | Mapper chaque connexion sur WidgetBlueprint (liaisons de champs MVVM, liaisons d'événements, délégués et liais |
| `WidgetStaticAnalysisToolset.GetWidgetTreeDepth` | `NOUVEAU` | Renvoyer la profondeur maximale de l’arborescence de widgets. Profondeur : racine sans enfants = 0 ; racine +  |
| `WidgetStaticAnalysisToolset.TraceWidgetPropertyOverrides` | `NOUVEAU` | Tracer chaque écriture détectable statiquement vers une propriété de widget à travers toute l'arborescence, en |

## Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) (`03_pose_geometrie_graybox` — 85 outils)
*Responsable : Outbox / Scripts pose*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorToolset.AddTag` | `NOUVEAU` | Adds an Actor tag to an actor. |
| `ActorToolset.SetActorTransform` | `NOUVEAU` | Mettre à jour la position, la rotation et/ou l'échelle d'un acteur. Conserver la valeur actuelle de tout param |
| `ActorToolset.SetLabel` | `NOUVEAU` | Sets the human-friendly name of the actor, without surrounding whitespace. Raises if the label is empty, "None |
| `GeometryTools.append_box` | `NOUVEAU` | Appends a box of the given dimensions to the component's mesh. |
| `GeometryTools.append_cone` | `NOUVEAU` | Appends a cone (or truncated cone) to the component's mesh. |
| `GeometryTools.append_cylinder` | `NOUVEAU` | Appends a cylinder of the given radius and height to the component's mesh. |
| `GeometryTools.append_disc` | `NOUVEAU` | Appends a flat disc to the component's mesh. |
| `GeometryTools.append_sphere` | `NOUVEAU` | Appends a sphere of the given radius to the component's mesh. |
| `GeometryTools.append_torus` | `NOUVEAU` | Appends a torus to the component's mesh. |
| `LevelToolset.AddToSceneFromClass` | `NOUVEAU` | Creates a new instance of the specified Actor class at the specified transform. A class the project's class fi |
| `LevelToolset.ReplaceActorsWithClass` | `NOUVEAU` | Replaces actors in the scene with new instances of a native Actor class, matching the editor's "Replace Select |
| `LevelToolset.SetActorFolder` | `NOUVEAU` | Attribuer un acteur au dossier spécifié dans l'organiseur.  Crée automatiquement le dossier s'il n'existe pas. |
| `LevelToolset.SetActorHidden` | `NOUVEAU` | Afficher ou masquer l'acteur dans le hublot de l'éditeur et dans l'organiseur.  Il s'agit de la même visibilit |
| `PCGEditorSubsystem.AddCommentBox` | `NOUVEAU` | Adds a comment box around the given nodes.  Note: If the bounding box of the nodes include other nodes, they w |
| `PCGEditorSubsystem.AddNode` | `NOUVEAU` | Adds a native node to the graph. |
| `PCGEditorSubsystem.AddSubgraphNode` | `NOUVEAU` | Adds a subgraph node to the graph. |
| `PCGEditorSubsystem.CancelExecution` | `NOUVEAU` | Cancels the generation associated with an async result, including dependent tasks. Waiting results complete wi |
| `PCGEditorSubsystem.CollapseNodesToSubgraph` | `NOUVEAU` | Collapses at least two nodes into a subgraph. Empty AssetPath creates an embedded graph; otherwise creates a n |
| `PCGEditorSubsystem.ConnectNodePins` | `NOUVEAU` | Add an edge between two nodes connected to the specified pins. |
| `PCGEditorSubsystem.CreateGraph` | `NOUVEAU` | Creates a new unsaved PCG graph asset with a unique name. |
| `PCGEditorSubsystem.DisconnectNodePins` | `NOUVEAU` | Removes the edge between two nodes connected to the specified pins. |
| `PCGEditorSubsystem.DrawSpline` | `NOUVEAU` | Triggers the user to draw a spline in the viewport to be used later in the world building. Waits for the user  |
| `PCGEditorSubsystem.ExecuteGraphInstance` | `NOUVEAU` | Schedules generation and returns immediately. Returns an error if the source is already generating. Allow edit |
| `PCGEditorSubsystem.ExecuteTransientGraphAsync` | `NOUVEAU` | Executes a transient instance of the PCG graph asynchronously with the specified parameters. Await the returne |
| `PCGEditorSubsystem.GetExecutionSources` | `NOUVEAU` | Returns registered execution sources as JSON entries with executionSource, gridSize and gridCoordinates. Pass  |
| `PCGEditorSubsystem.GetGraphDescription` | `NOUVEAU` | Returns the description of a PCG graph. |
| `PCGEditorSubsystem.GetGraphInstanceParams` | `NOUVEAU` | Gets the graph instance params of a specific actor, actor MUST have a graph instance |
| `PCGEditorSubsystem.GetGraphSchema` | `NOUVEAU` | Returns the schema for a PCG Graph's graph parameters |
| `PCGEditorSubsystem.GetGraphStructure` | `NOUVEAU` | Returns the graph's name, description, nodes, and connections. |
| `PCGEditorSubsystem.GetNativeNodeSchema` | `NOUVEAU` | Returns the schema for a PCG node type including input/output pins, parameters, and their types. |
| `PCGEditorSubsystem.GetNodeDataView` | `NOUVEAU` | Returns a JSON Data View of a specific node's output data from the supplied execution source. Enables source a |
| `PCGEditorSubsystem.GetNodeInfo` | `NOUVEAU` | Returns node details including name, position, and all parameter values. |
| `PCGEditorSubsystem.IsGraphAutomaticRegenerationPaused` | `NOUVEAU` | Returns whether automatic regeneration is paused for the graph by the user or scripting. Excludes temporary no |
| `PCGEditorSubsystem.ListAvailableSubgraphs` | `NOUVEAU` | Lists the PCG graphs that can be used with the Subgraph native node. Only these graphs should be used with the |
| `PCGEditorSubsystem.ListEmbeddedSubgraphs` | `NOUVEAU` | Lists the embedded graphs owned by Graph, including unused ones. An embedded Graph lists its owner's graphs. |
| `PCGEditorSubsystem.ListGraphInstances` | `NOUVEAU` | Gets all actors with a PCG graph instance in the scene. |
| `PCGEditorSubsystem.ListNativeNodes` | `NOUVEAU` | Returns a list of available native PCG node type names. |
| `PCGEditorSubsystem.RepositionNode` | `NOUVEAU` | Change the position of node. |
| `PCGEditorSubsystem.ResetGraphInstanceParams` | `NOUVEAU` | Resets the given graph instance params back to the graph's default values. Actor MUST have a graph instance. |
| `PCGEditorSubsystem.SaveDataAsAsset` | `NOUVEAU` | Exports a data collection to a PCG Data Asset using the attribute inspector's save operation. Game thread only |
| `PCGEditorSubsystem.SetGraphAutomaticRegenerationPaused` | `NOUVEAU` | Controls automatic graph regeneration without requiring an open graph editor. Shares the toolbar's transient p |
| `PCGEditorSubsystem.SetGraphDescription` | `NOUVEAU` | Set the description of a PCGGraph |
| `PCGEditorSubsystem.SetGraphInstanceParams` | `NOUVEAU` | Sets the graph instance params of a specific actor, actor MUST have a graph instance |
| `PCGEditorSubsystem.SetGraphParams` | `NOUVEAU` | Adds one or more graph user parameters to a specific PCG graph, such that they will be overridable in per grap |
| `PCGEditorSubsystem.SetNodeComment` | `NOUVEAU` | Change the comment on the specified node. |
| `PCGEditorSubsystem.SpawnGraphInstance` | `NOUVEAU` | Spawns a PCG Volume with associated Graph Instance into the scene, optionally with Graph Param overrides. |
| `PCGEditorSubsystem.TryAddEdge` | `NOUVEAU` | Adds a direct edge and returns true, including for an existing connection. Rejection raises a script error and |
| `PCGEditorSubsystem.UpdateCommentBox` | `NOUVEAU` | Updates an existing comment box with new nodes and value.  Note: If the bounding box of the nodes include othe |
| `PCGEditorSubsystem.UpdateNode` | `NOUVEAU` | Updates a node by changing its params and/or title. |
| `PCGEditorSubsystem.ValidateEdge` | `NOUVEAU` | Returns whether the pins can connect directly without modifying the graph. Invalid nodes or pin labels raise a |
| `PCGEditorSubsystem.WaitForGraphInstance` | `NOUVEAU` | Returns an async result for the source's current generation, without starting or restarting it. Returns an err |
| `PCGSpatialToolset.RunPCGInstantGraph` | `NOUVEAU` | Runs an instant PCG graph with the specified parameters. Returns an asynchronous result containing execution m |
| `PCGToolset.AddCommentBox` | `NOUVEAU` | Ajouter une zone de commentaire autour des nœuds donnés  Remarque : si la boîte englobante des nœuds inclut d' |
| `PCGToolset.AddNode` | `NOUVEAU` | Ajouter un nœud natif au graphique. |
| `PCGToolset.AddSubgraphNode` | `NOUVEAU` | Ajouter un nœud de sous-graphique au graphique. |
| `PCGToolset.ConnectNodePins` | `NOUVEAU` | Ajouter une arête entre deux nœuds connectés aux broches spécifiées. |
| `PCGToolset.CreateGraph` | `NOUVEAU` | Créer une nouvelle ressource de graphique PCG enregistrée. |
| `PCGToolset.DisconnectNodePins` | `NOUVEAU` | Supprimer l'arête entre deux nœuds connectés aux broches spécifiées. |
| `PCGToolset.DrawSpline` | `NOUVEAU` | Incite l'utilisateur à dessiner une spline dans le hublot pour l'utiliser plus tard dans la construction du mo |
| `PCGToolset.ExecuteGraphInstance` | `NOUVEAU` | Schedules generation. Allow editor ticks until the returned result is complete, then inspect Error and Value ( |
| `PCGToolset.GetExecutionSources` | `NOUVEAU` | Returns registered execution sources as JSON entries with executionSource, gridSize and gridCoordinates. Pass  |
| `PCGToolset.GetGraphDescription` | `NOUVEAU` | Renvoie la description d'un graphique PCG. |
| `PCGToolset.GetGraphInstanceParams` | `NOUVEAU` | Obtenir les paramètres d'instance de graphique d'un acteur spécifique, l'acteur DOIT avoir une instance de gra |
| `PCGToolset.GetGraphSchema` | `NOUVEAU` | Renvoie le schéma pour les paramètres de graphique d'un graphique PCG |
| `PCGToolset.GetGraphStructure` | `NOUVEAU` | Renvoyer la structure complète d'un graphique PCG, y compris tous les nœuds, les connexions, les paramètres ex |
| `PCGToolset.GetNativeNodeSchema` | `NOUVEAU` | Renvoyer le schéma pour un type de nœud PCG, y compris les broches d'entrée/sortie, les paramètres et leurs ty |
| `PCGToolset.GetNodeDataView` | `NOUVEAU` | Returns a JSON Data View of a specific node's output data from the supplied execution source. Enables source a |
| `PCGToolset.GetNodeInfo` | `NOUVEAU` | Renvoie les détails du nœud, y compris le nom, la position et toutes les valeurs des paramètres. |
| `PCGToolset.ListAvailableSubgraphs` | `NOUVEAU` | Énumère les graphiques PCG qui peuvent être utilisés avec le nœud natif Subgraph. Seuls ces graphiques doivent |
| `PCGToolset.ListGraphInstances` | `NOUVEAU` | Obtenir tous les acteurs avec une instance de graphique PCG dans la scène. |
| `PCGToolset.ListNativeNodes` | `NOUVEAU` | Renvoie une liste des noms de types de nœuds PCG natifs disponibles. |
| `PCGToolset.RepositionNode` | `NOUVEAU` | Modifier la position du nœud |
| `PCGToolset.ResetGraphInstanceParams` | `NOUVEAU` | Réinitialise les paramètres d'instance de graphique donnés aux valeurs par défaut du graphique. L'acteur DOIT  |
| `PCGToolset.SetGraphDescription` | `NOUVEAU` | Définir la description d'un PCGGraph |
| `PCGToolset.SetGraphInstanceParams` | `NOUVEAU` | Définit les paramètres d'instance de graphique d'un acteur spécifique, l'acteur DOIT avoir une instance de gra |
| `PCGToolset.SetGraphParams` | `NOUVEAU` | Ajouter un ou plusieurs paramètres utilisateur de graphique à un graphique PCG spécifique, de manière à ce qu' |
| `PCGToolset.SetNodeComment` | `NOUVEAU` | Modifier le commentaire sur le nœud spécifié. |
| `PCGToolset.SpawnGraphInstance` | `NOUVEAU` | Générer un volume PCG avec une instance de graphique associée dans la scène, éventuellement avec des remplacem |
| `PCGToolset.UpdateCommentBox` | `NOUVEAU` | Met à jour une boîte de commentaire existante avec de nouveaux nœuds et valeurs.  Remarque : si la boîte englo |
| `PCGToolset.UpdateNode` | `NOUVEAU` | Met à jour un nœud en modifiant ses paramètres et/ou son titre. |
| `PCGToolset.WaitForGraphInstance` | `NOUVEAU` | Returns an async result for the source's current generation, without starting or restarting it. Returns an err |
| `PrimitiveToolset.AddCone` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cône à un acteur. |
| `PrimitiveToolset.AddCube` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cube à un acteur. |
| `PrimitiveToolset.AddCylinder` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cylindre à un acteur. |
| `PrimitiveToolset.AddSphere` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de sphère à un acteur. |

## Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures (`04_assets_catalogue_import` — 100 outils)
*Responsable : Outbox / Phase 5 Vrais objets*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AssetToolset.AddUserAssetTags` | `NOUVEAU` | Ajouter les balises de ressource utilisateur spécifiées à une ressource  Transmettre les noms des balises sans |
| `AssetToolset.Exists` | `NOUVEAU` | Déterminer si un dossier ou une ressource existe. |
| `AssetToolset.FindAssets` | `NOUVEAU` | Rechercher dans le projet les ressources correspondant à des critères spécifiques. Seules les ressources enreg |
| `AssetToolset.FixUpRedirectors` | `NOUVEAU` | Corriger les redirecteurs d'objets situés au chemin spécifié ou en dessous, en réorientant les ressources qui  |
| `AssetToolset.GetAssetClass` | `NOUVEAU` | Obtenir la classe d'une ressource. |
| `AssetToolset.GetAssetContentRoots` | `NOUVEAU` | Renvoyer les racines connues du navigateur de contenu dans le projet actuel. |
| `AssetToolset.GetAssetTags` | `NOUVEAU` | Obtenir les balises du registre des ressources pour une ressource. |
| `AssetToolset.GetDependencies` | `NOUVEAU` | Répertorier les ressources dont dépend la ressource spécifiée. |
| `AssetToolset.GetMetadataTags` | `NOUVEAU` | Obtenir les balises de métadonnées d'une ressource. |
| `AssetToolset.GetReferencers` | `NOUVEAU` | Répertorier les ressources qui font référence à la ressource spécifiée. |
| `AssetToolset.GetUserAssetTags` | `NOUVEAU` | Obtenir les balises de ressource utilisateur d'une ressource.  Les balises de ressource utilisateur sont des é |
| `AssetToolset.GetVirtualPaths` | `NOUVEAU` | Convertir les chemins internes des ressources/dossiers en chemins virtuels du navigateur de contenu.  Dans la  |
| `AssetToolset.ListFolders` | `NOUVEAU` | Répertorier les dossiers contenus dans un dossier. |
| `AssetToolset.LoadAsset` | `NOUVEAU` | Charger une ressource depuis le projet. |
| `AssetToolset.ReloadAsset` | `NOUVEAU` | Recharger une ressource à partir du disque, en ignorant toutes les modifications non enregistrées en mémoire. |
| `AssetToolset.UpdateMetadataTags` | `NOUVEAU` | Définir ou supprimer les balises de métadonnées d'une ressource |
| `AssetToolset.ValidateAssets` | `NOUVEAU` | Valider les ressources spécifiées et renvoyer les erreurs et avertissements détectés. |
| `ControlRigSequencerEditorLibrary.GetSkeletalMeshComponentWorldTransform` | `NOUVEAU` | Get SkeletalMeshComponent World Transform at a specific time |
| `ControlRigSequencerEditorLibrary.GetSkeletalMeshComponentWorldTransforms` | `NOUVEAU` | Get SkeletalMeshComponents World Transforms at specific times |
| `ControlRigSequencerEditorLibrary.GetSkeletalMeshComponentWorldTransformsAsync` | `NOUVEAU` | GetSkeletalMeshComponentWorldTransforms read after the next editor world tick. See GetSkeletalMeshComponentWor |
| `CurveTableToolset.AddKey` | `NOUVEAU` | Ajouter une clé à une ligne. |
| `CurveTableToolset.AddRow` | `NOUVEAU` | Ajouter une ligne à la table de courbes avec une valeur par défaut facultative. |
| `CurveTableToolset.Create` | `NOUVEAU` | Créer une ressource CurveTable. |
| `CurveTableToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources CurveTable |
| `CurveTableToolset.GetKeys` | `NOUVEAU` | Renvoyer toutes les clés d'une ligne. |
| `CurveTableToolset.ImportFile` | `NOUVEAU` | Imports a file from disk as a CurveTable asset. The file's first column is the row name; subsequent columns ar |
| `CurveTableToolset.ListRows` | `NOUVEAU` | Répertorier les noms de toutes les lignes de la table de courbes. |
| `CurveTableToolset.SetKeys` | `NOUVEAU` | Remplacer toutes les clés d'une ligne par la liste fournie. |
| `DataTableToolset.AddRows` | `NOUVEAU` | Ajouter de nouvelles lignes avec des valeurs par défaut à la table de données. |
| `DataTableToolset.Create` | `NOUVEAU` | Créer une ressource DataTable avec le schéma de colonnes spécifié. |
| `DataTableToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources DataTable. |
| `DataTableToolset.GetRows` | `NOUVEAU` | Renvoyer les valeurs des colonnes d'une ou plusieurs lignes sous forme de chaîne JSON. |
| `DataTableToolset.GetSchema` | `NOUVEAU` | Renvoyer le schéma de colonnes de la table de données sous forme de chaîne JSON. |
| `DataTableToolset.ImportFile` | `NOUVEAU` | Imports a file from disk as a DataTable asset. The file's columns must match the property names in Schema. Use |
| `DataTableToolset.ListRows` | `NOUVEAU` | Répertorier les noms de toutes les lignes de la table de données |
| `DataTableToolset.SearchRowStructs` | `NOUVEAU` | Rechercher les structures qui peuvent être utilisées comme schéma DataTable. |
| `DataTableToolset.SetRows` | `NOUVEAU` | Définir les valeurs des colonnes d'une ou plusieurs lignes. |
| `DeformerGraphScriptingSubsystem.SetPreviewMesh` | `NOUVEAU` | Catalogue / Fab / Import 3D / Tables |
| `FabLibraryToolset.GetFabListingDetails` | `NOUVEAU` | Reads the full details of one Fab listing: description, tags, licenses and their prices, rating.  Use this aft |
| `FabLibraryToolset.InstallFabListing` | `NOUVEAU` | Adds something the user owns on Fab, or a free listing, to the open project - UEFN content, a UEFN source proj |
| `FabLibraryToolset.SearchFabListings` | `NOUVEAU` | Searches the whole Fab marketplace, as JSON: { query, results: [...], nextCursor }.  Use this when the user wa |
| `FabLibraryToolset.SearchFabMyLibrary` | `NOUVEAU` | Lists or searches the user's Fab library - everything they have a license to on Fab, across every asset format |
| `FabLibraryToolset.SearchFabSellers` | `NOUVEAU` | Finds Fab sellers by name, as JSON: { query, results: [...], nextCursor }.  Use this to turn a seller's name i |
| `LevelToolset.AddToSceneFromAsset` | `NOUVEAU` | Creates a new actor in the scene from an asset. An asset the project's permissions hide is refused like a miss |
| `LevelToolset.ReplaceActorsWithAsset` | `NOUVEAU` | Replaces actors in the scene with new actors created from an asset (e.g. a static mesh, Blueprint, or particle |
| `MeshPartitionToolsetSubsystem.CreateRectangleMeshPartition` | `NOUVEAU` | Create a rectangular Mesh Partition in the current editor world, partitioned into a grid of sections. |
| `PhysicsAssetToolset.GetBodyMassScale` | `INCONNU` | Renvoyer le multiplicateur d'échelle de masse du corps donné. |
| `PhysicsAssetToolset.GetBodyNames` | `VERIFIE` | Renvoyer le nom de l'os pour chaque corps rigide dans une ressource physique. |
| `PhysicsAssetToolset.GetBodyPhysicsMode` | `INCONNU` | Renvoyer le mode de simulation physique pour le corps donné. |
| `PhysicsAssetToolset.GetBodyShapes` | `INCONNU` | Renvoyer toutes les formes de collision attribuées à un corps. |
| `PhysicsAssetToolset.GetConstraints` | `VERIFIE` | Renvoyer toutes les contraintes de la ressource physique avec leurs limites angulaires actuelles. |
| `PlaysetEditorSubsystem.FindPlaysetItemsForActorClass` | `NOUVEAU` | The playset items that place actors of a class, for when the class or its Blueprint is refused because the pro |
| `PlaysetEditorSubsystem.GeneratePlayset` | `NOUVEAU` | Save the playset level open in the editor and regenerate the playset built from it, creating the playset if th |
| `PlaysetEditorSubsystem.GetPlaysetActorCounts` | `NOUVEAU` | How many actors of each class a playset places, counted from its level when it was last generated. Use it afte |
| `PlaysetEditorSubsystem.GetPlaysetFingerprint` | `NOUVEAU` | A fingerprint of everything a playset places, as baked by its last generation: each actor's class, baked prope |
| `RigMapperAssetService.CreateDefinition` | `NOUVEAU` | Create a new RigMapper definition asset. The package is left dirty; call SaveDefinition to persist. Refuses to |
| `RigMapperAssetService.GetContentBrowserSelection` | `NOUVEAU` | Assets currently selected in the Content Browser, so a request like "use the selected mesh as the source" can  |
| `RigMapperAssetService.OpenDefinition` | `NOUVEAU` | Open (or focus) the definition editor for the asset. Creating the editor also creates the definition's editor  |
| `RigMapperAssetService.OpenDefinitionAtPath` | `NOUVEAU` | Load a definition from an object or package path and open its editor. Use this after ListDefinitions, which do |
| `RigMapperAssetService.OpenPosePairs` | `NOUVEAU` | Show the Pose Pairs tab of the definition editor, opening the editor first if needed. The tab shares its sessi |
| `RigMapperAssetService.ResolveSyncConflict` | `NOUVEAU` | Resolve a sync conflict (GetDocument reports it): the definition changed outside the graph (bake, JSON import) |
| `RigMapperAssetService.SaveDefinition` | `NOUVEAU` | Apply any unapplied editor graph and save the definition package to disk. Restricted to /Temp and project cont |
| `SemanticSearchToolset.FindSimilar` | `NOUVEAU` | Find assets whose embeddings are semantically similar to the given asset's embedding. Vector-only (no BM25). T |
| `SemanticSearchToolset.GetSupportedClasses` | `NOUVEAU` | Lists the classes covered by the SemanticSearch index |
| `SemanticSearchToolset.IsClassSupported` | `NOUVEAU` | Reports whether the SemanticSearch index covers the given class, The indexed class set is determined at runtim |
| `SemanticSearchToolset.Search` | `NOUVEAU` | Run a semantic search over the Content Browser assets indexed by the SemanticSearch plugin. |
| `SkeletalMeshToolset.AddSocket` | `NOUVEAU` | Ajouter un connecteur nommé à un maillage squelettique et le rattacher à un os.  Les connecteurs sont des poin |
| `SkeletalMeshToolset.AssignPhysicsAsset` | `NOUVEAU` | Assigner une ressource physique à un maillage squelettique.  La ressource physique doit être compatible avec l |
| `SkeletalMeshToolset.GetBoneChildren` | `NOUVEAU` | Renvoyer les enfants directs d'un os. |
| `SkeletalMeshToolset.GetBoneNames` | `NOUVEAU` | Renvoyer les noms de tous les os d'un maillage squelettique dans l'ordre hiérarchique.  Les noms des os permet |
| `SkeletalMeshToolset.GetBoneParent` | `NOUVEAU` | Renvoyer le nom de l'os parent d'un os, ou une chaîne vide pour l'os racine. |
| `SkeletalMeshToolset.GetBounds` | `NOUVEAU` | Renvoyer le volume englobant d'un maillage squelettique dans l'espace local.  Les limites englobantes représen |
| `SkeletalMeshToolset.GetLodCount` | `NOUVEAU` | Renvoyer le nombre de LOD d'une ressource de maillage squelettique. |
| `SkeletalMeshToolset.GetMorphTargetNames` | `NOUVEAU` | Renvoyer les noms de toutes les cibles de morphose d'un maillage squelettique.  Les cibles de morphose (formes |
| `SkeletalMeshToolset.GetPhysicsAsset` | `NOUVEAU` | Renvoyer la ressource physique attribuée à un maillage squelettique.  La ressource physique définit les corps  |
| `SkeletalMeshToolset.GetSectionCount` | `NOUVEAU` | Renvoyer le nombre de sections d'un LOD précis d'un maillage squelettique.  Les sections correspondent à des c |
| `SkeletalMeshToolset.GetSkeleton` | `NOUVEAU` | Renvoyer la ressource de squelette associée à un maillage squelettique.  Le squelette définit la hiérarchie de |
| `SkeletalMeshToolset.GetSocketBone` | `NOUVEAU` | Renvoyer le nom de l'os auquel un connecteur est rattaché. |
| `SkeletalMeshToolset.GetSocketNames` | `NOUVEAU` | Renvoyer les noms de tous les connecteurs d'un maillage squelettique.  Les connecteurs sont des points d'attac |
| `SkeletalMeshToolset.GetSocketTransform` | `NOUVEAU` | Renvoyer la transformation locale d'un connecteur par rapport à son os parent. |
| `SkeletalMeshToolset.GetVertexCount` | `NOUVEAU` | Renvoyer le nombre de vertex d'un LOD précis d'un maillage squelettique. |
| `SkeletalMeshToolset.ImportFile` | `NOUVEAU` | Imports a mesh file from disk as a SkeletalMesh asset.  Imports through Interchange with the project's import  |
| `SkeletalMeshToolset.SetSocketTransform` | `NOUVEAU` | Définir la transformation locale d'un connecteur par rapport à son os parent. Tout élément non fourni conserve |
| `StaticMeshToolset.GenerateConvexCollisions` | `NOUVEAU` | Générer des formes de collision à enveloppe convexe pour un maillage statique.  Les enveloppes convexes fourni |
| `StaticMeshToolset.GenerateLods` | `NOUVEAU` | Générer automatiquement des LOD pour un maillage statique par réduction du nombre de triangles.  Chaque entrée |
| `StaticMeshToolset.GetBounds` | `NOUVEAU` | Renvoyer la boîte englobante d'un maillage statique dans l'espace local. |
| `StaticMeshToolset.GetCollisionComplexity` | `NOUVEAU` | Renvoyer le comportement de traçage de collision d'un maillage statique. |
| `StaticMeshToolset.GetLodCount` | `NOUVEAU` | Renvoyer le nombre de LOD d'une ressource de maillage statique. |
| `StaticMeshToolset.GetLodThresholds` | `NOUVEAU` | Renvoyer les seuils de taille à l'écran auxquels chaque LOD devient actif.  La taille à l'écran correspond au  |
| `StaticMeshToolset.GetQualityLevelMinLod` | `NOUVEAU` | Renvoyer les remplacements de LOD minimum par niveau de qualité d'un maillage statique.  Le LOD min. est le pl |
| `StaticMeshToolset.GetQualityLevelMinLodDefault` | `NOUVEAU` | Renvoyer le LOD min. de repli pour les niveaux de qualité sans remplacement explicite. |
| `StaticMeshToolset.GetTriangleCount` | `NOUVEAU` | Renvoyer le nombre de triangles d'un LOD précis d'un maillage statique. |
| `StaticMeshToolset.GetVertexCount` | `NOUVEAU` | Renvoyer le nombre de vertex d'un LOD précis d'un maillage statique. |
| `StaticMeshToolset.ImportFile` | `NOUVEAU` | Imports a mesh file from disk as a StaticMesh asset.  Imports through Interchange with the project's import se |
| `StaticMeshToolset.IsNaniteMesh` | `NOUVEAU` | Indiquer s'il s'agit d'un maillage Nanite.  Cette valeur reflète l'état actuel du maillage, elle peut donc pré |
| `StaticMeshToolset.SetCollisionComplexity` | `NOUVEAU` | Définir le comportement de traçage de collision d'un maillage statique. |
| `StaticMeshToolset.SetLodThresholds` | `NOUVEAU` | Définir les seuils de taille à l'écran auxquels chaque LOD devient actif.  Les seuils doivent être dans un ord |
| `StaticMeshToolset.SetNaniteEnabled` | `NOUVEAU` | Activer ou désactiver Nanite pour un maillage statique.  La modification de ce paramètre déclenche une nouvell |
| `StaticMeshToolset.SetQualityLevelMinLod` | `NOUVEAU` | Fusionner les remplacements de LOD min. par niveau de qualité dans un maillage statique.  Les niveaux de quali |
| `StaticMeshToolset.SetQualityLevelMinLodDefault` | `NOUVEAU` | Définir le LOD min. de repli pour les niveaux de qualité sans remplacement explicite.  Les remplacements exist |

## Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay (`05_devices_gameplay` — 15 outils)
*Responsable : Game Designer / Outbox*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `CaptureManagerDeviceTools.DiscoverDevices` | `NOUVEAU` | Finds capture devices (e.g. Live Link Face) on the local network. Sends a discovery request and listens for re |
| `CaptureManagerDeviceTools.DownloadDeviceTakes` | `NOUVEAU` | Copies takes from a capture device (e.g. Live Link Face) into a local folder, one after another. Use TakeName  |
| `CaptureManagerDeviceTools.ListDeviceTakes` | `NOUVEAU` | Lists the takes stored on one capture device. Connects, reads the take list, and disconnects; pass each TakeNa |
| `CreativeDeviceSubsystem.AddEventBinding` | `NOUVEAU` | Bind a source device's event to a target device's function so the event triggers it (idempotent -- re-binding  |
| `CreativeDeviceSubsystem.GetBindingOptions` | `NOUVEAU` | Get the source events and target functions a device exposes for binding. |
| `CreativeDeviceSubsystem.GetClassicDeviceOptionValues` | `NOUVEAU` | List the values one user option of a placed classic device accepts, for an option whose values ListClassicDevi |
| `CreativeDeviceSubsystem.ListClassicDeviceOptions` | `NOUVEAU` | List a placed classic (Blueprint) device's user options (the settings its Details panel exposes) with the valu |
| `CreativeDeviceSubsystem.ListDeviceAssets` | `NOUVEAU` | List the project's placeable Creative devices -- classic (Blueprint) and Verse (creative_device). Raises while |
| `CreativeDeviceSubsystem.ListEventBindings` | `NOUVEAU` | List the event bindings currently wired into a device's target functions. |
| `CreativeDeviceSubsystem.SetClassicDeviceOption` | `NOUVEAU` | Set one user option on a placed classic device, rejecting any value the option does not accept and any option  |
| `FortPlayerToolset.GetLocalPlayerState` | `NOUVEAU` | Snapshots the local player's pawn transform, velocity and control rotation |
| `GameplayTagsToolset.FindReferencersByTag` | `INCONNU` | Renvoyer les ressources qui font référence à une balise de jeu. |
| `GameplayTagsToolset.GetTagInfo` | `VERIFIE` | Renvoyer des informations détaillées sur une balise de jeu en particulier. |
| `GameplayTagsToolset.ListTags` | `VERIFIE` | Renvoyer les balises de jeu enregistrées dans le projet. |
| `GameplayTagsToolset.ListTagsInSource` | `VERIFIE` | Renvoyer toutes les balises de jeu définies dans une source de balises spécifique. |

## Phase 2A/3/5/7 · Code Verse, Compilation & Editables (`06_verse_code_build` — 21 outils)
*Responsable : Programmeur Verse / Scripts*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `SessionToolset.GetVerseOutput` | `NOUVEAU` | Read the Verse output of the play-in-client session, as reported by the server (local or remote): Print() outp |
| `ValkyrieProjectManager.GetVerseDomain` | `NOUVEAU` | Get the Verse domain of the logged-in account or of a team: the first segment of the Verse paths of the projec |
| `ValkyrieProjectManager.ValidateProjectVersePath` | `NOUVEAU` | Check with Content Service that a Verse path can be assigned to a new project, before CreateProject: the path  |
| `VerseFieldsToolset.GetSupportedVerseFieldTypes` | `INCONNU` | Accepted Spec.Type / Spec.EventParameterTypes values. Query this instead of assuming a fixed list -- it reads  |
| `VerseFieldsToolset.ListVerseFields` | `INCONNU` | Lists the Verse-authored fields on a Widget Blueprint. |
| `VerseSourceEditorSubsystem.BuildAll` | `NOUVEAU` | Compile the Verse code of the project. The build starts on a later tick and never waits on a dialog. From Pyth |
| `VerseSourceEditorSubsystem.Copy` | `NOUVEAU` | Copy a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseSourceEditorSubsystem.CreateDirectory` | `NOUVEAU` | Create a directory, including any missing parent directories. |
| `VerseSourceEditorSubsystem.FileTree` | `NOUVEAU` | Render a directory's .verse files as a compact tree. Other files, and subdirectories with no .verse file anywh |
| `VerseSourceEditorSubsystem.GetLastBuildDiagnostics` | `NOUVEAU` | The diagnostics of the most recent Verse build, however it was started; empty before the first build. |
| `VerseSourceEditorSubsystem.GetProjectInfo` | `NOUVEAU` | Describe the active Verse project. Does not raise when none is active; check bIsActive. |
| `VerseSourceEditorSubsystem.GetWorkspaceFolders` | `NOUVEAU` | List the mounts of the Verse workspace: the project's own package first, then the read-only folders it depends |
| `VerseSourceEditorSubsystem.ListFiles` | `NOUVEAU` | List a directory's .verse files and subdirectories (other files are omitted). |
| `VerseSourceEditorSubsystem.ReadFile` | `NOUVEAU` | Read a .verse file. |
| `VerseSourceEditorSubsystem.Replace` | `NOUVEAU` | Replace OldString with NewString in a .verse file. |
| `VerseSourceEditorSubsystem.SearchFiles` | `NOUVEAU` | Search .verse files for a pattern. |
| `VerseSourceEditorSubsystem.WriteFile` | `NOUVEAU` | Create, overwrite, or edit a region of a .verse file. |
| `VerseTagsEditorSubsystem.AddActorTags` | `NOUVEAU` | Adds to the first editable Verse Tag Markup component, creating one if needed. A tag replaces its ancestors th |
| `VerseTagsEditorSubsystem.FindActorsWithTags` | `NOUVEAU` | Loaded actors in the current level, sorted by label. A tag also matches its descendants. |
| `VerseTagsEditorSubsystem.GetActorTags` | `NOUVEAU` | Stored tags only, without the ancestors they imply. |
| `VerseTagsEditorSubsystem.ListTags` | `NOUVEAU` | The tags the Details panel offers in the current level, parents first. Empty while a Verse build updates them. |

## Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles (`07_materiaux_lumiere_captures` — 133 outils)
*Responsable : DA / Critique / Finitions*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `CaptureManagerInspectionTools.InspectCapturedTake` | `NOUVEAU` | Inspects capture content on disk before ingest and reports its frame rate, timecode, and stream layout. Use af |
| `CaptureManagerInspectionTools.InspectFootageCapture` | `NOUVEAU` | Inspecter une ressource FootageCaptureData qui a déjà été ingérée et signaler sa disposition de flux. À utilis |
| `CaptureManagerInspectionTools.ReadFootageCaptureFrame` | `NOUVEAU` | Reads one decoded camera frame from an already-ingested FootageCaptureData asset for visual review. Use when a |
| `ControlRigSequencerEditorLibrary.SetSelectionSetsUseViewportSelection` | `NOUVEAU` | Set whether selection sets act on the actors selected in the viewport, or on the actors marked active. Raises  |
| `CurveAtlasToolset.AddGradient` | `NOUVEAU` | Ajouter un dégradé à un atlas comme une nouvelle ligne finale. |
| `CurveAtlasToolset.CreateAtlas` | `NOUVEAU` | Créer une nouvelle ressource d'atlas de courbes ne contenant aucun dégradé. |
| `CurveAtlasToolset.CreateGradient` | `NOUVEAU` | Créer une nouvelle ressource de dégradé de couleurs linéaires, initialisée avec une progression opaque du noir |
| `CurveAtlasToolset.GetAlphaStops` | `NOUVEAU` | Renvoyer les points d'arrêt alpha d'un dégradé dans l'ordre chronologique. Seules les clés dont les tangentes  |
| `CurveAtlasToolset.GetChannelKeys` | `NOUVEAU` | Renvoyer les clés brutes d'un canal d'un dégradé, y compris les tangentes. |
| `CurveAtlasToolset.GetColorStops` | `NOUVEAU` | Renvoyer les points d'arrêt de couleur d'un dégradé dans l'ordre chronologique. Seuls les dégradés dont les co |
| `CurveAtlasToolset.GetGradients` | `NOUVEAU` | Renvoyer les dégradés d'un atlas dans l'ordre des lignes. |
| `CurveAtlasToolset.SampleGradient` | `NOUVEAU` | Évaluer un dégradé en appliquant les ajustements de teinte, de saturation, de luminosité, de vibrance et de pl |
| `CurveAtlasToolset.SetAlphaStops` | `NOUVEAU` | Remplacer les points d'arrêt alpha d'un dégradé, en laissant ses clés de couleur intactes. |
| `CurveAtlasToolset.SetChannelKeys` | `NOUVEAU` | Remplacer les clés brutes d'un canal d'un dégradé, en laissant les autres canaux intacts. Les tangentes des cl |
| `CurveAtlasToolset.SetColorStops` | `NOUVEAU` | Remplacer les points d'arrêt de couleur d'un dégradé, en laissant ses clés alpha intactes. |
| `CurveAtlasToolset.SetGradients` | `NOUVEAU` | Remplacer les dégradés d'un atlas et reconstruire sa texture une seule fois. |
| `EditorAppToolset.CaptureAssetImage` | `VERIFIE` | Rendre une vignette pour la ressource spécifiée (par ex. maillages statiques, maillages squelettiques, squelet |
| `EditorAppToolset.CaptureEditorImage` | `VERIFIE` | Capturer une image de toute l'application de l'éditeur telle que l'utilisateur la voit. |
| `EditorAppToolset.GetCameraTransform` | `VERIFIE` | Renvoyer la position et la rotation de la caméra du hublot de niveau. |
| `EditorAppToolset.SetCameraTransform` | `VERIFIE` | Définir la position et/ou la rotation de la caméra du hublot du niveau. Conserver la valeur actuelle de tout p |
| `EditorAppToolset.SetViewportViewMode` | `VERIFIE` | Définir le mode d’affichage du hublot actif de l’éditeur de niveau (par ex. Éclairé, non éclairé, fils de fer, |
| `LevelSequenceEditorBlueprintLibrary.IsCameraCutLockedToViewport` | `NOUVEAU` | Vérifier si le verrouillage du hublot sur les coupes de la caméra est activé |
| `LevelSequenceEditorSubsystem.CreateCameraBinding` | `NOUVEAU` | Create a cine camera in the active Sequencer and return its binding. A spawnable camera is owned by the sequen |
| `LevelSequenceEditorSubsystem.SetLockCameraCutToViewportAsync` | `NOUVEAU` | Set camera-cut viewport locking and wait for evaluation. |
| `MaterialInstanceToolset.ClearParameters` | `NOUVEAU` | Effacer tous les remplacements de paramètres d'une instance de matériau pour rétablir les valeurs par défaut d |
| `MaterialInstanceToolset.Create` | `NOUVEAU` | Créer une ressource MaterialInstanceConstant dérivée d'un matériau parent.  Les instances de matériaux exposen |
| `MaterialInstanceToolset.Diff` | `NOUVEAU` | Renvoyer les différences textuelles lisibles entre deux ressources MaterialInstanceConstant. |
| `MaterialInstanceToolset.GetScalarParameter` | `NOUVEAU` | Obtenir la valeur actuelle d'un paramètre scalaire d'une instance de matériau. |
| `MaterialInstanceToolset.GetStaticSwitchParameter` | `NOUVEAU` | Obtenir la valeur d'un paramètre de commutateur statique d'une instance de matériau.  Remarque : le remplaceme |
| `MaterialInstanceToolset.GetTextureParameter` | `NOUVEAU` | Obtenir la texture assignée à un paramètre de texture sur une instance de matériau. |
| `MaterialInstanceToolset.GetVectorParameter` | `NOUVEAU` | Obtenir la valeur actuelle d'un paramètre de vecteur d'une instance de matériau. |
| `MaterialInstanceToolset.ListParameters` | `NOUVEAU` | Renvoyer tous les paramètres exposés par un matériau ou une instance, avec leurs noms et leurs types. |
| `MaterialInstanceToolset.SetParameterOverride` | `NOUVEAU` | Activer ou désactiver le remplacement d'un paramètre sur une instance de matériau.  L'activation définit le re |
| `MaterialInstanceToolset.SetParent` | `NOUVEAU` | Modifier le parent d'une instance de matériau. |
| `MaterialInstanceToolset.SetScalarParameter` | `NOUVEAU` | Définir la valeur d'un paramètre scalaire d'une instance de matériau. |
| `MaterialInstanceToolset.SetStaticSwitchParameter` | `NOUVEAU` | Définir la valeur d'un paramètre de commutateur statique d'une instance de matériau. |
| `MaterialInstanceToolset.SetTextureParameter` | `NOUVEAU` | Assigner une texture à un paramètre de texture d'une instance de matériau. |
| `MaterialInstanceToolset.SetVectorParameter` | `NOUVEAU` | Définir la valeur d'un paramètre de vecteur d'une instance de matériau. |
| `MaterialToolset.AddExpression` | `NOUVEAU` | Ajouter un nœud d'expression à un graphique de matériau ou MaterialFunction. |
| `MaterialToolset.ConnectExpressions` | `NOUVEAU` | Connecter la broche de sortie d'un nœud d'expression à la broche d'entrée d'un autre nœud d'expression. |
| `MaterialToolset.ConnectToOutput` | `NOUVEAU` | Connecter la sortie d'un nœud d'expression à l'une des propriétés de sortie du matériau. |
| `MaterialToolset.CreateFunction` | `NOUVEAU` | Créer une ressource MaterialFunction vide. |
| `MaterialToolset.CreateMaterial` | `NOUVEAU` | Créer une ressource de matériau vide.  Avertissement : chaque nouveau matériau augmente les temps de compilati |
| `MaterialToolset.CreateParameterCollection` | `NOUVEAU` | Créer une ressource MaterialParameterCollection (MPC) vide.  Une MPC contient des paramètres Scalar et Vector  |
| `MaterialToolset.DiffFunction` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources MaterialFunction. |
| `MaterialToolset.DiffMaterial` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources de matériaux. |
| `MaterialToolset.DisconnectExpressions` | `NOUVEAU` | Déconnecter la broche d'entrée d'un nœud d'expression, en supprimant tout ce qui y est connecté. |
| `MaterialToolset.DisconnectFromOutput` | `NOUVEAU` | Déconnecter l'expression actuellement connectée à une propriété de sortie du matériau. |
| `MaterialToolset.GetExpressionInputNames` | `NOUVEAU` | Renvoyer les noms de toutes les broches d'entrée d'un nœud d'expression de matériau.  Utiliser ces noms comme  |
| `MaterialToolset.GetExpressionInputs` | `NOUVEAU` | Renvoyer les connexions actuelles de chaque broche d'entrée d'une expression de matériau.  Utiliser cette fonc |
| `MaterialToolset.GetExpressionOutputNames` | `NOUVEAU` | Renvoyer les noms de toutes les broches de sortie d'un nœud d'expression de matériau.  Utiliser ces noms comme |
| `MaterialToolset.GetExpressions` | `NOUVEAU` | Renvoyer tous les nœuds d'expression d'un graphique de matériau ou MaterialFunction. |
| `MaterialToolset.GetPropertyInput` | `NOUVEAU` | Renvoyer l'expression et la broche de sortie qui alimentent une propriété de sortie du matériau.  Utiliser pou |
| `MaterialToolset.GetReferencingMaterials` | `NOUVEAU` | Renvoyer les données de ressource de tous les matériaux qui référencent cette MaterialFunction. |
| `MaterialToolset.GetStatistics` | `NOUVEAU` | Renvoyer les statistiques des shaders compilés pour un matériau ou une MaterialInstance sur la plateforme de s |
| `MaterialToolset.LayoutExpressions` | `NOUVEAU` | Organiser automatiquement tous les nœuds d'expression d'un graphique de matériau ou MaterialFunction. |
| `MaterialToolset.ListExpressionClasses` | `NOUVEAU` | Renvoyer les sous-classes de MaterialExpression valides pour le contexte donné.  Utiliser les résultats avec A |
| `MaterialToolset.ListParameterGroups` | `NOUVEAU` | Renvoyer les noms uniques des groupes de paramètres définis dans un matériau ou une MaterialFunction.  Les par |
| `MaterialToolset.Recompile` | `NOUVEAU` | Recompiler un matériau ou une MaterialFunction après modification.  Pour les MaterialFunctions, recompiler éga |
| `MetaSoundAuthoringToolset.AttachBuilderToAsset` | `NOUVEAU` | Joindre un constructeur modifiable à un MetaSound existant sous BuilderName, en ciblant la page.  Le construct |
| `MetaSoundAuthoringToolset.BuildToAsset` | `NOUVEAU` | Écrire le constructeur dans une NOUVELLE ressource sur le disque. Renvoyer le chemin d’objet de la nouvelle re |
| `MetaSoundAuthoringToolset.CommitBuilderToAsset` | `NOUVEAU` | Enregistrer les modifications d’un constructeur joint dans sa ressource source. Renvoyer le chemin de la resso |
| `MetaSoundAuthoringToolset.CreatePatchPresetBuilder` | `NOUVEAU` | Même contrat que CreateSourcePresetBuilder, pour les parents de MetaSoundPatch. |
| `MetaSoundAuthoringToolset.CreateSourcePresetBuilder` | `NOUVEAU` | Créer un préréglage de source sur une MetaSoundSource existante. Les entrées de l’enregistrement renvoyé const |
| `MetaSoundAuthoringToolset.DetachBuilderFromAsset` | `NOUVEAU` | Désenregistrer un constructeur joint et supprimer son enregistrement de jonction. Renvoyer BuilderName. Les mo |
| `MetaSoundAuthoringToolset.FindMetaSoundAssets` | `NOUVEAU` | Ressources MetaSound dans le contenu, triées par chemin d’accès. Où commence la création de préréglages : chac |
| `MetaSoundAuthoringToolset.SetDefaults` | `NOUVEAU` | Définir les valeurs par défaut sur les broches de nœud et les entrées de graphique. Une broche de nœud apparte |
| `MovieSceneSectionExtensions.SetCameraCutBinding` | `NOUVEAU` | Assign a camera binding. Supply RootSequence for a binding in another sequence; instances must be unique in th |
| `NiagaraToolset_Assets.FindNiagaraScripts` | `INCONNU` | Recherche des ressources UNiagaraScript correspondant aux filtres donnés. |
| `NiagaraToolset_Assets.GetAssetDiscoveryInfo` | `INCONNU` | Renvoie les groupes de découverte de ressources configurés du projet. |
| `NiagaraToolset_Assets.GetNiagaraScriptDigest` | `VERIFIE` | Renvoie les métadonnées de balise du registre des ressources décodées pour une ressource de script Niagara. |
| `NiagaraToolset_Component.GetUserVariables` | `INCONNU` | Renvoyer toutes les valeurs de variables d'utilisateur actuellement définies sur le composant. Ce paramètre ré |
| `NiagaraToolset_Component.GetVariable` | `VERIFIE` | Obtenir la valeur actuelle d'une variable utilisateur spécifique sur le composant. Ce paramètre récupère la va |
| `NiagaraToolset_Component.SetSystem` | `VERIFIE` | Définit le système Niagara pour un composant. Utiliser ceci au lieu de définir directement la propriété de res |
| `NiagaraToolset_Component.SetVariable` | `VERIFIE` | Définit la valeur d'une variable utilisateur sur le composant. Cela remplace la valeur par défaut d'un paramèt |
| `NiagaraToolset_Info.UEnum_Info` | `VERIFIE` | Renvoyer des informations sur un UEnum et toutes ses valeurs. TOUJOURS appeler cette fonction lors de l’utilis |
| `NiagaraToolset_System.GetAvailableDynamicInputs` | `VERIFIE` | Renvoyer toutes les ressources de module d'entrée dynamique disponibles compatibles avec le type donné. Les en |
| `NiagaraToolset_System.GetDataInterfaceSchema` | `VERIFIE` | Renvoyer le schéma de propriété pour une classe d'interface de données spécifique. Décrire toutes les propriét |
| `NiagaraToolset_System.GetDynamicInputChain` | `VERIFIE` | Renvoyer la chaîne récursive complète pour une entrée dynamique : les métadonnées de topologie et les valeurs  |
| `NiagaraToolset_System.GetDynamicInputSchemaFromAsset` | `VERIFIE` | Renvoyer le schéma pour une ressource d'entrée dynamique. Fonction autonome qui ne nécessite pas de contexte s |
| `NiagaraToolset_System.GetEmitterData` | `VERIFIE` | Renvoyer les valeurs de propriété d'émetteur sous la forme d'un blob de chaîne JSON unique dans PropertyValues |
| `NiagaraToolset_System.GetEmitterInputValues` | `VERIFIE` | Renvoyer toutes les valeurs d'entrée résolues pour chaque module sur les quatre piles de scripts d'émetteurs.  |
| `NiagaraToolset_System.GetEmitterSchema` | `VERIFIE` | Renvoyer le schéma de propriété pour l'émetteur Niagara. Décrire toutes les propriétés disponibles et leurs ty |
| `NiagaraToolset_System.GetEmitterSummary` | `VERIFIE` | Renvoyer les métadonnées légères de l'émetteur : nom, état activé, cible de simulation, classes de rendu. Util |
| `NiagaraToolset_System.GetEmitterTopology` | `VERIFIE` | Renvoyer la topologie complète de l'émetteur : quatre piles de scripts avec tous les modules et les entrées, r |
| `NiagaraToolset_System.GetModuleInputValues` | `VERIFIE` | Renvoyer les valeurs d'entrée résolues pour un seul module. Utiliser lorsque vous avez besoin de valeurs pour  |
| `NiagaraToolset_System.GetModuleSchema` | `VERIFIE` | Renvoyer le schéma d'un module et de toutes ses entrées. Appeler après avoir vu un module dans la topologie po |
| `NiagaraToolset_System.GetModuleSchemaFromAsset` | `VERIFIE` | Renvoyer le schéma d'une ressource de module. Fonction autonome qui ne nécessite pas de contexte de système ;  |
| `NiagaraToolset_System.GetModuleTopology` | `VERIFIE` | Renvoyer la topologie du module : les métadonnées et toutes les entrées (nom/type/visibilité uniquement, pas d |
| `NiagaraToolset_System.GetRendererData` | `VERIFIE` | Renvoyer les valeurs de propriété du moteur de rendu. Récupérer les valeurs actuelles de toutes les propriétés |
| `NiagaraToolset_System.GetRendererSchema` | `VERIFIE` | Renvoyer le schéma de propriété pour une classe d'outil de rendu spécifique. Décrire toutes les propriétés dis |
| `NiagaraToolset_System.GetScriptStackInputValues` | `VERIFIE` | Renvoyer toutes les valeurs d'entrée résolues pour chaque module de la pile de scripts donnée. Une entrée FNia |
| `NiagaraToolset_System.GetScriptStackTopology` | `VERIFIE` | Renvoyer la topologie de la pile de scripts : tous les modules et leurs entrées dans l'ordre d'exécution. Tous |
| `NiagaraToolset_System.GetStackInputData` | `VERIFIE` | Renvoyer la valeur d'entrée d'un module de pile. Récupérer la valeur et la configuration actuelles pour un par |
| `NiagaraToolset_System.GetStackInputSchema` | `VERIFIE` | Renvoyer le schéma pour une seule entrée de module dans la pile. Décrire le type, les métadonnées et les optio |
| `NiagaraToolset_System.GetStackInputTopology` | `VERIFIE` | Renvoyer la topologie d'entrée de pile : nom, type, visibilité, adaptabilité. Aucune donnée utile de valeur. P |
| `NiagaraToolset_System.GetStackIssues` | `VERIFIE` | Renvoyer tous les problèmes de pile (erreurs, avertissements, informations) de la pile du module Niagara, y co |
| `NiagaraToolset_System.GetSystemCompileState` | `VERIFIE` | Renvoyer l'état de compilation actuel d'un système Niagara : statut agrégé, événements de compilation par scri |
| `NiagaraToolset_System.GetSystemData` | `VERIFIE` | Renvoyer les valeurs de propriété système. Récupérer les valeurs actuelles de toutes les propriétés configurab |
| `NiagaraToolset_System.GetSystemDependencies` | `VERIFIE` | Renvoyer les quatre ensembles Used* (rendus, interfaces de données, modules, entrées dynamiques) recueillis au |
| `NiagaraToolset_System.GetSystemSchema` | `VERIFIE` | Renvoyer le schéma de propriété pour le système Niagara. Décrire toutes les propriétés disponibles et leurs ty |
| `NiagaraToolset_System.GetSystemSummary` | `VERIFIE` | Renvoyer des métadonnées système légères : nom, variables utilisateur et une entrée récapitulative par émetteu |
| `NiagaraToolset_System.GetUserVariables` | `INCONNU` | Renvoyer toutes les variables utilisateur définies sur le système. Les variables utilisateur sont des paramètr |
| `RenderToolset.RenderAsset` | `NOUVEAU` | Renders a thumbnail image of a content-browser asset (mesh, material, texture, etc.). |
| `RenderToolset.RenderLevelActors` | `NOUVEAU` | Orbit-renders one or more actors placed in the current level. Cameras are positioned around the combined bound |
| `RenderToolset.RenderLevelPOVs` | `NOUVEAU` | Renders one square image per camera transform, all sharing the same resolution and FOV. |
| `SceneCaptureToolset.Capture` | `NOUVEAU` | Renders offscreen from the given world and camera using the specified mode. Use ListModes for names available  |
| `SceneCaptureToolset.CaptureActiveEditorView` | `NOUVEAU` | Capturer la caméra de l'éditeur active hors écran en utilisant le mode demandé, sans modifier le hublot. Les a |
| `SceneCaptureToolset.CaptureEditorViewport` | `NOUVEAU` | Redraws and captures an editor viewport with its view and post-process state: a level viewport or an asset edi |
| `SceneCaptureToolset.CaptureGameViewport` | `NOUVEAU` | Captures the current Game or PIE viewport as Slate draws it, with UMG and any other UI over the viewport, such |
| `SceneCaptureToolset.DescribeMode` | `NOUVEAU` | Décrire l'objectif, l'interprétation, les limites, les sous-modes enregistrés et la valeur par défaut d'un mod |
| `SceneCaptureToolset.GetActiveEditorView` | `NOUVEAU` | Snapshots a level editor viewport's world, camera and clipping planes: ViewportId's, or the active one. Asset  |
| `SceneCaptureToolset.ListEditorViewports` | `NOUVEAU` | Lists the open level and asset editor viewports, with ids to pass as Options.ViewportId or to CaptureEditorVie |
| `SceneCaptureToolset.ListModes` | `NOUVEAU` | Lists canonical names of modes that can capture in this build and session. Aliases are not listed separately.  |
| `SceneCaptureToolset.ListViewportRecordings` | `NOUVEAU` | Lists this session's viewport recordings, including the active one. |
| `SceneCaptureToolset.ListViews` | `NOUVEAU` | Snapshots actors with active camera components and player camera managers in the given world. Preserves custom |
| `SceneCaptureToolset.ListWorlds` | `NOUVEAU` | Répertorier les mondes de l'éditeur, du PIE et du jeu dans les contextes de monde du moteur, y compris les mon |
| `SceneCaptureToolset.RecordViewport` | `NOUVEAU` | Records a viewport for DurationSeconds, then completes with the finalized file. Canceling the call stops the r |
| `SceneCaptureToolset.StartViewportRecording` | `NOUVEAU` | Starts recording a viewport to an MP4 as the user sees it and returns at once; StopViewportRecording finishes  |
| `SceneCaptureToolset.StopViewportRecording` | `NOUVEAU` | Stops a recording and completes once its file is finalized. A recording that already ended returns its result. |
| `SkeletalMeshToolset.GetMaterial` | `NOUVEAU` | Renvoyer le matériau attribué à un créneau nommé d'un maillage squelettique. |
| `SkeletalMeshToolset.GetMaterialSlots` | `NOUVEAU` | Renvoyer les noms de tous les créneaux de matériau d'un maillage squelettique.  Les noms de créneaux de matéri |
| `SkeletalMeshToolset.SetMaterial` | `NOUVEAU` | Assigner un matériau à un créneau nommé d'une ressource de maillage squelettique.  Cela affecte toutes les ins |
| `SoundWaveToolset.ImportFile` | `NOUVEAU` | Imports an audio file from disk as a SoundWave asset.  Accepts the extensions SoundFactory declares: wav, aif, |
| `StaticMeshToolset.GetMaterial` | `NOUVEAU` | Renvoyer le matériau assigné à un créneau nommé d'un maillage statique. |
| `StaticMeshToolset.GetMaterialSlots` | `NOUVEAU` | Renvoyer les noms de tous les créneaux de matériau d'un maillage statique.  Les noms de créneaux de matériaux  |
| `StaticMeshToolset.SetMaterial` | `NOUVEAU` | Assigner un matériau à un créneau nommé d'une ressource de maillage statique.  Cela affecte toutes les instanc |
| `TextureToolset.ExportPng` | `NOUVEAU` | Exporter une texture vers un fichier PNG sur le disque. |
| `TextureToolset.GetSize` | `NOUVEAU` | Renvoyer les dimensions d'une Texture2D en pixels. |
| `TextureToolset.ImportFile` | `NOUVEAU` | Imports an image file from disk as a Texture2D asset. |
| `TextureToolset.ReadTexture` | `NOUVEAU` | Lire une Texture et la renvoyer sous forme d'image. |
| `WidgetFinderSubsystem.ClearHighlight` | `NOUVEAU` | Remove any highlight overlay drawn by Highlight. |
| `WidgetFinderSubsystem.Highlight` | `NOUVEAU` | Outline every match in the live UI with the Widget Reflector's debug border, to see what a query selects. Need |

## Toutes phases · Persistance (Save, is_dirty) & Rollback (`08_persistance_save_rollback` — 10 outils)
*Responsable : Outbox / Sécurité*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AssetToolset.IsDirty` | `NOUVEAU` | Vérifier si une ressource contient des modifications non enregistrées. |
| `AssetToolset.SaveAsset` | `NOUVEAU` | Enregistrer une ressource sur le disque. |
| `LevelToolset.RemoveFromScene` | `NOUVEAU` | Supprimer un acteur de la scène. |
| `LevelToolset.SaveActor` | `NOUVEAU` | Enregistrer l'acteur sur le disque. |
| `ValkyrieRevisionControl.CheckIn` | `NOUVEAU` | Save every unsaved asset, then check in every pending change of the connected project as one revision. Does no |
| `ValkyrieRevisionControl.GetRevisionControlStatus` | `NOUVEAU` | Describe the revision control state of the editor and of the main project. |
| `ValkyrieRevisionControl.OpenProjectFromRevisionControl` | `NOUVEAU` | Open a project from its revision control as the main project, downloading it into a new folder first, as the p |
| `ValkyrieRevisionControl.RecoverProjectFromRevisionControl` | `NOUVEAU` | Relink a project whose local copy was lost to its Lore backup, as the project browser's "search for backup" ac |
| `ValkyrieRevisionControl.SetProjectRevisionControlProvider` | `NOUVEAU` | Switch the main project to a revision control provider and connect to it, as the Revision Control menu does. C |
| `ValkyrieRevisionControl.SyncToRevision` | `NOUVEAU` | Save every unsaved asset, then sync the connected project's files from revision control and reload the synced  |

## Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape) (`09_memoire_perf_terrain` — 37 outils)
*Responsable : Optimisation / Audit*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `EditorAppToolset.ListEditorModes` | `VERIFIE` | Répertorier les identifiants de tous les modes d’éditeur enregistrés (par ex. "EM_Default", "EM_Landscape", "E |
| `InsightsTargetToolset.ListCaptures` | `NOUVEAU` | The captures taken through these tools in this editor session. Other trace files in the profiling directory ar |
| `InsightsTargetToolset.ListSavedCaptures` | `NOUVEAU` | The trace files in the profiling directory, including the captures these tools took in earlier editor sessions |
| `InsightsTargetToolset.ListTargets` | `NOUVEAU` | Lists the client and server processes of the running session. The other profiling toolsets take an InstanceId  |
| `MaterialCostToolset.GetCost` | `NOUVEAU` | Get Cost |
| `MaterialCostToolset.GetGraph` | `NOUVEAU` | Get Graph |
| `MemoryCalculationToolset.FindSample` | `NOUVEAU` | Returns the world's sample whose location is nearest Location. The nearest sample approximates what loads ther |
| `MemoryCalculationToolset.GetPackageDetails` | `NOUVEAU` | Returns one package's dependencies, referencers, referencing cells and actors, and where it loads. |
| `MemoryCalculationToolset.GetSummary` | `NOUVEAU` | Returns one completed calculation's verdict and its worlds. |
| `MemoryCalculationToolset.ListPackageGroups` | `NOUVEAU` | Groups the packages a filter selects, largest first. With FilterBy and FilterGroupId, nests one grouping under |
| `MemoryCalculationToolset.ListPackages` | `NOUVEAU` | Returns the packages a filter selects, largest first. |
| `MemoryCalculationToolset.ListResults` | `NOUVEAU` | Returns every completed calculation of the editor session, one per version, newest request first. |
| `MemoryCalculationToolset.ListSamples` | `NOUVEAU` | Returns a world's samples, worst first. The world's NumSamples is the total. |
| `MemorySnapshotToolset.CanSnapshot` | `NOUVEAU` | Whether a memory snapshot can be taken from this target. Only local clients are supported. |
| `MemorySnapshotToolset.TakeSnapshot` | `NOUVEAU` | Takes a detailed memory snapshot of the target and writes it to a trace file.  The file records every loaded U |
| `ProfilerToolset.AcquireSource` | `NOUVEAU` | Acquires one of the session's processes as a profiling source. Not allowed while sampling. Processes report as |
| `ProfilerToolset.ClearSamples` | `NOUVEAU` | Discards the samples collected from every source, including any Monitor Performance or the profiler panel coll |
| `ProfilerToolset.GetMetricHotspots` | `NOUVEAU` | Returns the sampled cells where one metric is furthest from budget, worst first, one entry per cell. A server  |
| `ProfilerToolset.GetMetricStats` | `NOUVEAU` | Returns the aggregated sample values for one metric on one source. |
| `ProfilerToolset.GetMonitorPerformanceEnabled` | `NOUVEAU` | Whether Monitor Performance, the real-time out-of-budget warning, is on. Not needed to sample. |
| `ProfilerToolset.GetSamplingStatus` | `NOUVEAU` | Returns whether a session exists, whether it is sampling, and who started it. Creates nothing. |
| `ProfilerToolset.ListClients` | `NOUVEAU` | Lists the client and server processes the profiler has discovered, acquired or not. The first call starts disc |
| `ProfilerToolset.ListMetrics` | `NOUVEAU` | Lists the quantity metrics a source can report, with their budgets and whether each is enabled. Reports no mea |
| `ProfilerToolset.ListSources` | `NOUVEAU` | Lists every acquired source, with the handles the other tools take. |
| `ProfilerToolset.OpenProfiler` | `NOUVEAU` | Opens the Spatial Profiler panel without changing its selection. |
| `ProfilerToolset.ReleaseSource` | `NOUVEAU` | Releases a process's source, discarding its samples. Not allowed while sampling. |
| `ProfilerToolset.RevealMetric` | `NOUVEAU` | Opens the Spatial Profiler panel focused on one metric of one source. |
| `ProfilerToolset.SetEnabledMetrics` | `NOUVEAU` | Sets which of a source's metrics get sampled. Metrics not in the list are disabled. |
| `ProfilerToolset.StartSampling` | `NOUVEAU` | Starts sampling the enabled metrics of every acquired source. If sampling is already running, completes at onc |
| `ProfilerToolset.StopSampling` | `NOUVEAU` | Stops sampling, whoever started it. Collected samples are kept. Stopping Monitor Performance turns its budget  |
| `RigMapperAssetService.CloseDefinition` | `NOUVEAU` | Close the definition editor. Closing applies the graph to the in-memory definition (the native editor behavior |
| `TimingProfilerToolset.CanCapture` | `NOUVEAU` | Whether a trace can be captured from this target. A server also needs secure tracing support on both ends; one |
| `TimingProfilerToolset.GetCaptureStatus` | `NOUVEAU` | Current recording state of the target. |
| `TimingProfilerToolset.GetRecordedChannels` | `NOUVEAU` | The trace channels StartCapture enables for a kind of target.  csv: CPU scopes on the game and render threads  |
| `TimingProfilerToolset.StartCapture` | `NOUVEAU` | Starts recording a trace from the target to a .utrace file. It runs until StopCapture, so the user reproduces  |
| `TimingProfilerToolset.StopCapture` | `NOUVEAU` | Stops the capture and waits for the file to be written.  The file's timeline starts at process launch, not at  |
| `ValkyrieProjectSize.FetchProjectLimits` | `NOUVEAU` | The publishing limits of the open project: the maximum download, upload and memory sizes, and file limits, tha |

## BLOQUÉ · Outils dangereux / destructifs / interdits (`10_dangereux_ou_interdits` — 178 outils)
*Responsable : Coupe-circuit (ne jamais appeler sans humain)*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorToolset.RemoveComponent` | `NOUVEAU` | Removes a component from an actor instance or blueprint. Raises if the component can't be removed. |
| `ActorToolset.RemoveTag` | `NOUVEAU` | Removes an Actor tag from an actor. |
| `AssetToolset.CreateFolder` | `NOUVEAU` | Créer un dossier au chemin spécifié. |
| `AssetToolset.Delete` | `NOUVEAU` | Supprimer une ressource ou un dossier. |
| `AssetToolset.Duplicate` | `NOUVEAU` | Créer une copie d'un dossier ou d'une ressource. |
| `AssetToolset.Move` | `NOUVEAU` | Déplacer ou renommer une ressource ou un dossier. |
| `AssetToolset.RemoveUserAssetTags` | `NOUVEAU` | Supprimer les balises de ressource utilisateur spécifiées d'une ressource  Transmettre les noms des balises sa |
| `CanvasCardToolset.RemoveCard` | `NOUVEAU` | Removes a Card with its history and the internal Collections only it consumed. Its Frame goes when left empty. |
| `ControlRigSequencerEditorLibrary.DeleteAllSelectionSets` | `NOUVEAU` | Delete every selection set of the focused level sequence, showing their controls first. Raises a script error  |
| `ControlRigSequencerEditorLibrary.DeleteAnimLayer` | `NOUVEAU` | Delete anim layer at specified index in the level sequence open in Sequencer. Deleting the last layer above th |
| `ControlRigSequencerEditorLibrary.DeleteConstraintKey` | `NOUVEAU` | Delete the Key for the Constraint at the specified time, as deleting it in Sequencer does: the child's compens |
| `ControlRigSequencerEditorLibrary.DeleteControlRigControlKeys` | `NOUVEAU` | Remove every key on controls, as Anim Details' Remove All Keys does: in the section keyed for each control, ea |
| `ControlRigSequencerEditorLibrary.DeleteControlRigSpace` | `NOUVEAU` | Supprimer la clé d'espace du Control Rig pour la commande au moment spécifié. Cela supprimera toutes les clés  |
| `ControlRigSequencerEditorLibrary.DeleteLinkedAnimSequence` | `NOUVEAU` | Remove the links between a binding and every AnimSequence linked to it, on both assets. Raises a script error  |
| `ControlRigSequencerEditorLibrary.DeleteLinkedAnimTrack` | `NOUVEAU` | Supprimer la piste d'animation liée et sa séquence d'animation liée pour la liaison donnée. |
| `ControlRigSequencerEditorLibrary.DeleteSelectionSet` | `NOUVEAU` | Delete a selection set, showing its controls first. Raises a script error if no level sequence is open in Sequ |
| `ControlRigSequencerEditorLibrary.DeleteTimeWarp` | `NOUVEAU` | Remove the time warp from a section |
| `ControlRigSequencerEditorLibrary.DuplicateAnimLayer` | `NOUVEAU` | Duplicate anim layer at specified index in the level sequence open in Sequencer |
| `ControlRigSequencerEditorLibrary.MoveConstraintKey` | `NOUVEAU` | Move the constraint active key in the current open Sequencer, as dragging it does: the child's compensation ke |
| `ControlRigSequencerEditorLibrary.MoveControlRigSpace` | `NOUVEAU` | Déplacer la touche d'espacement de Control Rig pour le contrôle au moment spécifié vers le nouveau moment. Cel |
| `ControlRigSequencerEditorLibrary.RemoveConstraint` | `NOUVEAU` | Remove a constraint, as deleting it in the Constraints panel does. With bCompensate the child keeps its world  |
| `ControlRigSequencerEditorLibrary.RemoveControlRigAvailableSpace` | `NOUVEAU` | Remove a space from a control's space picker list, as the level editor's Delete does; a space the rig asset li |
| `ControlRigSequencerEditorLibrary.RemoveControlRigOverride` | `NOUVEAU` | Remove a control setting override from the Control Rig's override assets, as Anim Details' Clear Override does |
| `ControlRigSequencerEditorLibrary.RemoveSelectedFromAnimLayer` | `NOUVEAU` | Remove the controls and objects selected in Sequencer from an anim layer, as the panel's Remove Selected does. |
| `ControlRigSequencerEditorLibrary.RemoveSelectionFromSelectionSet` | `NOUVEAU` | Remove the controls and actors selected in Sequencer from a selection set. Raises a script error if no level s |
| `ControlRigSequencerEditorLibrary.RenameControlRigControlChannels` | `NOUVEAU` | Renommer les canaux de Control Rig dans Sequencer aux nouveaux noms de contrôle spécifiés, qui doivent être pr |
| `ControlRigSequencerEditorLibrary.RenameControlRigPoseAssetControl` | `NOUVEAU` | Rename a control stored in a pose asset, for pasting onto a rig with other control names, as the Pose Library' |
| `CreativeDeviceSubsystem.RemoveEventBinding` | `NOUVEAU` | Remove an event binding from a source device's event to a target device's function. Also removes a binding who |
| `CurveAtlasToolset.RemoveGradient` | `NOUVEAU` | Supprimer un dégradé d'un atlas, en décalant les lignes suivantes vers le haut pour combler le vide. |
| `CurveTableToolset.RemoveRow` | `NOUVEAU` | Supprimer une ligne de la table de courbes. |
| `CurveTableToolset.RenameRow` | `NOUVEAU` | Renommer une ligne dans la table de courbes. |
| `DataTableToolset.RemoveRows` | `NOUVEAU` | Supprimer des lignes de la table de données. |
| `DataTableToolset.RenameRows` | `NOUVEAU` | Renommer une ou plusieurs lignes dans la table de données. |
| `DataflowScriptingSubsystem.RemoveAllLinks` | `NOUVEAU` | Nom destructif/sensible |
| `DataflowScriptingSubsystem.RemoveGraph` | `NOUVEAU` | Removes a sub-graph and its nodes. |
| `DataflowScriptingSubsystem.RemoveGraphBinding` | `NOUVEAU` | Removes a binding from the signature of a sub-graph, with its pins and links. |
| `DataflowScriptingSubsystem.RemoveLink` | `NOUVEAU` | Remove Link |
| `DataflowScriptingSubsystem.RemoveNodePins` | `NOUVEAU` | Removes the last added pins of a node whose FDataflowNodeInfo::bCanRemovePins is true, with their links. |
| `DataflowScriptingSubsystem.RemoveNodes` | `NOUVEAU` | Removes nodes and comments, and their links, as one undo step. Nothing is removed if any path is invalid. |
| `DataflowScriptingSubsystem.RemoveVariable` | `NOUVEAU` | Remove Variable |
| `DataflowScriptingSubsystem.RenameGraph` | `NOUVEAU` | Renames a sub-graph, and the nodes running it. The main graph has no name. |
| `DataflowScriptingSubsystem.RenameGraphBinding` | `NOUVEAU` | Renames a binding of the signature of a sub-graph, as its details panel does: its pins keep their links, also  |
| `DataflowScriptingSubsystem.RenameNode` | `NOUVEAU` | Renames a node, as editing its title in the graph editor does. What refers to the node by name keeps the old n |
| `DataflowScriptingSubsystem.RenameVariable` | `NOUVEAU` | Renames a variable, and updates the nodes reading it. |
| `DeformerGraphScriptingSubsystem.RemoveAllLinks` | `NOUVEAU` | Nom destructif/sensible |
| `DeformerGraphScriptingSubsystem.RemoveComponentBinding` | `NOUVEAU` | Removes a binding and every node reading it. The primary binding cannot be removed. |
| `DeformerGraphScriptingSubsystem.RemoveGraph` | `NOUVEAU` | Removes a graph and its nodes. The update graph cannot be removed. |
| `DeformerGraphScriptingSubsystem.RemoveGraphBinding` | `NOUVEAU` | Removes a binding from the signature of a sub-graph, with its pins and links. |
| `DeformerGraphScriptingSubsystem.RemoveKernelBinding` | `NOUVEAU` | Removes a binding, with its pin and links. |
| `DeformerGraphScriptingSubsystem.RemoveKernelInputGroup` | `NOUVEAU` | Removes a secondary input group, with its bindings, pins and links. |
| `DeformerGraphScriptingSubsystem.RemoveLink` | `NOUVEAU` | Remove Link |
| `DeformerGraphScriptingSubsystem.RemoveLoopBinding` | `NOUVEAU` | Remove Loop Binding |
| `DeformerGraphScriptingSubsystem.RemoveNodes` | `NOUVEAU` | Removes nodes and their links, as one undo step. Nothing is removed if any path is invalid. |
| `DeformerGraphScriptingSubsystem.RemoveResource` | `NOUVEAU` | Removes a resource and every node accessing it. |
| `DeformerGraphScriptingSubsystem.RemoveVariable` | `NOUVEAU` | Removes a variable and every node reading it. |
| `DeformerGraphScriptingSubsystem.RenameBinding` | `NOUVEAU` | Renames a binding and its pins. Links are kept. |
| `DeformerGraphScriptingSubsystem.RenameComponentBinding` | `NOUVEAU` | The primary binding keeps its name. |
| `DeformerGraphScriptingSubsystem.RenameGraph` | `NOUVEAU` | Renames a trigger graph, function graph or sub-graph. The setup and update graphs keep their names. |
| `DeformerGraphScriptingSubsystem.RenameKernelInputGroup` | `NOUVEAU` | Renames a secondary input group, which is also the HLSL namespace of its bindings. Links are kept. |
| `DeformerGraphScriptingSubsystem.RenameResource` | `NOUVEAU` | Nom destructif/sensible |
| `DeformerGraphScriptingSubsystem.RenameVariable` | `NOUVEAU` | Nom destructif/sensible |
| `DoodleScriptSubsystem.MovePrimitives` | `NOUVEAU` | Moves primitives of a scene and returns them. |
| `DoodleScriptSubsystem.RemovePrimitives` | `NOUVEAU` | Removes primitives from a scene. |
| `EditorAppToolset.DestroyCollection` | `VERIFIE` | Supprimer la collection spécifiée. |
| `EditorAppToolset.RemoveAssetsFromCollection` | `VERIFIE` | Supprimer les ressources de la collection spécifiée. |
| `LevelSequenceEditorSubsystem.RemoveActorsFromBinding` | `NOUVEAU` | Removes the given actors from the binding. Raises an error when the list is empty or any actor is not bound to |
| `LevelSequenceEditorSubsystem.RemoveAllBindings` | `NOUVEAU` | Retirer tous les acteurs liés de cette piste |
| `LevelSequenceEditorSubsystem.RemoveInvalidBindings` | `NOUVEAU` | Supprimer les objets manquants associés à cette piste |
| `LevelToolset.DeleteFolder` | `NOUVEAU` | Deletes a folder from the outliner. Applies to the world's own folders only.  Actors directly in the folder ar |
| `LevelToolset.RemoveActorsFromDataLayer` | `NOUVEAU` | Supprimer des acteurs d'une couche de données. Les acteurs qui ne sont pas dans la couche restent inchangés. |
| `LevelToolset.RenameFolder` | `NOUVEAU` | Renames a folder in the outliner. Applies to the world's own folders only.  Updates the folder path for all ac |
| `MVVMToolset.AddViewModelProperty` | `DANGEREUX_UNTESTE` | Add a property to an existing ViewModel. The ViewModel is compiled automatically when it is next added to a wi |
| `MVVMToolset.AddViewModelToWidget` | `DANGEREUX_UNTESTE` | Adds a ViewModel to the WidgetBlueprint |
| `MVVMToolset.CreateViewBinding` | `DANGEREUX_UNTESTE` | Creates a View Binding from the SourceProperty to the Destination property. If ConversionName is given, that c |
| `MVVMToolset.CreateViewEventBinding` | `DANGEREUX_UNTESTE` | Creates a View Event Binding from the EventProperty to the Destination property. |
| `MVVMToolset.FixupMVVMData` | `DANGEREUX_UNTESTE` | Tenter de réparer les données MVVM. Cette fonction peut être appelée si les graphiques de blueprint générés pa |
| `MVVMToolset.RemoveViewCondition` | `NOUVEAU` | Supprimer une condition de la vue du blueprint de widget. Ce paramètre n'est pas pris en charge pendant l'exéc |
| `MVVMToolset.RemoveWidgetViewBinding` | `DANGEREUX_UNTESTE` | Supprimer la liaison de vue sur le WidgetBlueprint |
| `MVVMToolset.SetBindingMode` | `DANGEREUX_UNTESTE` | Définir le mode de liaison (OneTimeToDestination/OneWayToDestination/TwoWay/OneWayToSource) d'une liaison de v |
| `MVVMToolset.SetWidgetViewConfig` | `DANGEREUX_UNTESTE` | Writes the MVVM View configuration on the WidgetBlueprint's View. Every value in Configuration is written, so  |
| `MaterialToolset.DeleteExpression` | `NOUVEAU` | Supprimer un nœud d'expression d'un graphique de matériau ou MaterialFunction. |
| `MaterialToolset.DeleteParameterGroup` | `NOUVEAU` | Supprimer un groupe de paramètres et retirer du groupe tous les paramètres qui lui appartiennent.  Les express |
| `MaterialToolset.DeleteUnusedExpressions` | `NOUVEAU` | Supprimer tous les nœuds d'expression qui ne sont connectés à aucune sortie du matériau.  Utile pour nettoyer  |
| `MaterialToolset.RenameParameterGroup` | `NOUVEAU` | Renommer un groupe de paramètres dans toutes les expressions de paramètres d'un matériau ou d'une MaterialFunc |
| `MovieSceneBindingExtensions.Remove` | `NOUVEAU` | Supprimez la liaison spécifiée |
| `MovieSceneBindingExtensions.RemoveTrack` | `NOUVEAU` | Supprimez la piste spécifiée de cette liaison |
| `MovieSceneBindingTagExtensions.RemoveBindingTag` | `NOUVEAU` | Supprimer entièrement une balise de la séquence. Effacer l'étiquette de chaque liaison qui l'avait, et supprim |
| `MovieSceneFolderExtensions.RemoveChildFolder` | `NOUVEAU` | Supprimez un dossier enfant du dossier donné |
| `MovieSceneFolderExtensions.RemoveChildObjectBinding` | `NOUVEAU` | Remove an object binding from the given folder |
| `MovieSceneFolderExtensions.RemoveChildTrack` | `NOUVEAU` | Supprimer une piste du dossier donné |
| `MovieSceneSectionExtensions.RemoveChannelKeyAtFrame` | `NOUVEAU` | Remove the first key in a display-rate frame, including its subframes. Returns false if no key matches. |
| `MovieSceneSectionExtensions.RemoveDefault` | `NOUVEAU` | Clear the channel's default value. |
| `MovieSceneSectionExtensions.RemoveKey` | `NOUVEAU` | Remove a key only if its complete channel identity and live key handle match. |
| `MovieSceneSequenceExtensions.DeleteMarkedFrame` | `NOUVEAU` | Delete the user mark or mark range by index  @DeleteIndex The index to the user mark or mark range to delete |
| `MovieSceneSequenceExtensions.DeleteMarkedFrames` | `NOUVEAU` | Delete all user marks and mark ranges |
| `MovieSceneSequenceExtensions.RemoveRootFolderFromSequence` | `NOUVEAU` | Supprime un dossier racine de la séquence donnée. Lance une exception si le dossier spécifié n'est pas valide  |
| `MovieSceneSequenceExtensions.RemoveTrack` | `NOUVEAU` | Remove a root or binding track owned by this sequence. Returns false for a track this sequence does not contai |
| `MovieSceneTrackExtensions.RemoveSection` | `NOUVEAU` | Remove the specified section |
| `NiagaraToolset_System.AddEmitter` | `DANGEREUX_UNTESTE` | Ajouter un émetteur à un système Niagara. Le nouvel émetteur sera basé sur l'émetteur de modèle, héritant de s |
| `NiagaraToolset_System.AddModule` | `DANGEREUX_UNTESTE` | Ajouter un module à une pile de scripts. Le module sera inséré dans la pile d'exécution du script spécifié. Re |
| `NiagaraToolset_System.AddRenderer` | `DANGEREUX_UNTESTE` | Ajouter un moteur de rendu à un émetteur Créer un nouveau rendu du type spécifié et l'ajouter à la liste des r |
| `NiagaraToolset_System.AddSetParameterEntry` | `DANGEREUX_UNTESTE` | Ajoute un paramètre unique à un module SetParameters existant. Le module référencé par ModuleRef doit être un  |
| `NiagaraToolset_System.AddSetParametersModule` | `DANGEREUX_UNTESTE` | Ajoute un module SetParameters à une pile de scripts. Contrairement à AddModule qui nécessite une ressource de |
| `NiagaraToolset_System.AddUserVariables` | `DANGEREUX_UNTESTE` | Ajouter ou mettre à jour les variables utilisateur sur un système. Si une autre variable portant ce nom existe |
| `NiagaraToolset_System.ApplyStackIssueFix` | `DANGEREUX_UNTESTE` | Appliquer un correctif de problème de pile de style Fix identifié par IssueId et FixId. Les corrections de sty |
| `NiagaraToolset_System.CreateNiagaraSystem` | `DANGEREUX_UNTESTE` | Créer une nouvelle ressource de système Niagara. Le nouveau système sera basé sur le système de modèles, hérit |
| `NiagaraToolset_System.GetDynamicInputSchema` | `DANGEREUX_UNTESTE` | Renvoyer le schéma d'un module d'entrée dynamique dans la pile. Décrire les entrées et la configuration d'un g |
| `NiagaraToolset_System.RemoveEmitter` | `DANGEREUX_UNTESTE` | Supprime un émetteur d'un système. Supprime l'émetteur spécifié et tous les scripts, modules et rendus qui lui |
| `NiagaraToolset_System.RemoveModule` | `DANGEREUX_UNTESTE` | Supprime un module d'une pile de scripts. Supprime le module spécifié et toutes ses entrées de la pile d'exécu |
| `NiagaraToolset_System.RemoveRenderer` | `DANGEREUX_UNTESTE` | Supprime un rendu d'un émetteur. Supprime le rendu spécifié de la liste des rendus de l'émetteur. |
| `NiagaraToolset_System.RemoveSetParameterEntry` | `DANGEREUX_UNTESTE` | Supprime un paramètre d'un module SetParameters existant par nom. Le module référencé par ModuleRef doit être  |
| `NiagaraToolset_System.RemoveUserVariables` | `DANGEREUX_UNTESTE` | Supprimer les variables utilisateur d'un système. Supprime les variables utilisateur spécifiées de la collecti |
| `NiagaraToolset_System.SetEmitterData` | `DANGEREUX_UNTESTE` | Définir les valeurs de propriété sur un émetteur Niagara. Appliquer de nouvelles valeurs aux propriétés de niv |
| `NiagaraToolset_System.SetModuleEnabled` | `DANGEREUX_UNTESTE` | Définir si un module est activé. Les modules désactivés restent dans la pile mais ne s'exécutent pas. L'état a |
| `NiagaraToolset_System.SetRendererData` | `DANGEREUX_UNTESTE` | Définir les valeurs de propriété sur un outil de rendu Niagara. Appliquer de nouvelles valeurs aux propriétés  |
| `NiagaraToolset_System.SetStackInputData` | `DANGEREUX_UNTESTE` | Définit la valeur d'une entrée de module de pile et renvoie la valeur stockée résultante. Met à jour la valeur |
| `NiagaraToolset_System.SetSystemData` | `DANGEREUX_UNTESTE` | Définit les valeurs de propriété sur un système Niagara. Appliquer de nouvelles valeurs aux propriétés au nive |
| `PCGEditorSubsystem.DeleteEmbeddedSubgraph` | `NOUVEAU` | Deletes an embedded graph. Referenced graphs raise a script error unless bAllowReferenced is true, which clear |
| `PCGEditorSubsystem.RemoveCommentBox` | `NOUVEAU` | Removes a comment box from the graph. Does not affect the nodes it contains. |
| `PCGEditorSubsystem.RemoveGraphParams` | `NOUVEAU` | Removes graph parameters to a specific PCG graph, such that they are not overridable anymore. |
| `PCGEditorSubsystem.RemoveNode` | `NOUVEAU` | Removes the node from the graph, will also remove edges connected to the node. |
| `PCGEditorSubsystem.RenameEmbeddedSubgraph` | `NOUVEAU` | Changes an embedded graph's display name. Name must be nonempty and unique among its siblings, ignoring case. |
| `PCGToolset.RemoveCommentBox` | `NOUVEAU` | Supprimer un nœud de zone de commentaire du graphique. N'affecte pas les nœuds qu'il contient. |
| `PCGToolset.RemoveGraphParams` | `NOUVEAU` | Supprime les paramètres de graphique d'un graphique PCG spécifique, de sorte qu'ils ne soient plus modifiables |
| `PCGToolset.RemoveNode` | `NOUVEAU` | Supprimer le nœud du graphique, en supprimant également les arêtes connectées au nœud. |
| `PhysicsAssetToolset.AddBody` | `DANGEREUX_UNTESTE` | Ajouter un nouveau corps vide pour l'os donné. |
| `PhysicsAssetToolset.AddConstraint` | `DANGEREUX_UNTESTE` | Ajouter une nouvelle contrainte entre deux corps. Les deux corps doivent déjà exister. |
| `PhysicsAssetToolset.CreateFromMesh` | `DANGEREUX_UNTESTE` | Créer une ressource physique à partir d'un maillage squelettique, en générant automatiquement des corps de col |
| `PhysicsAssetToolset.RemoveBody` | `DANGEREUX_UNTESTE` | Supprimer le corps de l’os donné ainsi que toutes les contraintes qui y font référence. Déclencher une erreur  |
| `PhysicsAssetToolset.RemoveConstraint` | `DANGEREUX_UNTESTE` | Supprimer la contrainte entre deux corps. |
| `PhysicsAssetToolset.RemoveShape` | `DANGEREUX_UNTESTE` | Supprimer une primitive de collision d’un corps par nom. |
| `PhysicsAssetToolset.SetBodyMassScale` | `DANGEREUX_UNTESTE` | Définir le multiplicateur d’échelle de masse du corps donné. |
| `PhysicsAssetToolset.SetBodyPhysicsMode` | `DANGEREUX_UNTESTE` | Définir le mode de simulation physique du corps donné. |
| `PhysicsAssetToolset.SetBox` | `DANGEREUX_UNTESTE` | Ajouter ou remplacer une primitive de collision de boîte sur un corps. Si une forme portant le nom donné exist |
| `PhysicsAssetToolset.SetCapsule` | `DANGEREUX_UNTESTE` | Ajouter ou remplacer une primitive de collision de capsule sur un corps. Si une forme portant le nom donné exi |
| `PhysicsAssetToolset.SetConstraintLimits` | `DANGEREUX_UNTESTE` | Mettre à jour les limites angulaires d’une contrainte existante. |
| `PhysicsAssetToolset.SetSphere` | `DANGEREUX_UNTESTE` | Ajouter ou remplacer une primitive de collision de sphère sur un corps. Si une forme portant le nom donné exis |
| `PythonScriptingTools.execute_python` | `NOUVEAU` | Runs a Python script in the editor's interpreter on the game thread.  IMPORTANT: Call `read_me` once per conve |
| `RigMapperAssetService.DeleteDefinition` | `NOUVEAU` | Delete the definition asset and its package. Restricted to /Temp and project content roots. Refused while othe |
| `RigMapperAssetService.DuplicateDefinition` | `NOUVEAU` | Copy the asset to a new, unsaved package. The copy includes the editor graph; any unapplied graph edits travel |
| `RigMapperAuthoringSubsystem.RemoveExample` | `NOUVEAU` | Remove one example and its replay. Other examples, live poses and selections are unchanged. |
| `RigMapperAuthoringSubsystem.RenameExample` | `NOUVEAU` | Rename an example and its paired replay without changing its pose or current selections. Empty and duplicate l |
| `RigMapperGraphService.RemoveComment` | `NOUVEAU` | Delete a comment box, as one undo step. The nodes it enclosed stay. Visual only, like AddComment. |
| `RigMapperGraphService.RemoveNode` | `NOUVEAU` | Remove a node and all of its links. |
| `RigMapperGraphService.RenameNode` | `NOUVEAU` | Rename a node and update every reference. The new name must be unique within the node's namespace (feature/inp |
| `SceneGraphEditorSubsystem.DeleteEntity` | `NOUVEAU` | Delete a Verse entity from the current editor scene. Also destroys its child entities and components. |
| `SceneGraphEditorSubsystem.RemoveComponent` | `NOUVEAU` | Remove a component from a Verse entity. |
| `SceneGraphEditorSubsystem.RenameEntity` | `NOUVEAU` | Rename a Verse entity, changing the label the outliner shows. |
| `SessionToolset.PushChanges` | `DANGEREUX_UNTESTE` | Re-send modified project data to the connected server. |
| `SessionToolset.StartGame` | `DANGEREUX_UNTESTE` | Start the in-game match on the connected server. |
| `SessionToolset.StartSession` | `DANGEREUX_UNTESTE` | Upload the open project and launch a play-in-client session. |
| `SessionToolset.StopGame` | `DANGEREUX_UNTESTE` | Stop the running in-game match on the connected server. |
| `SessionToolset.StopSession` | `DANGEREUX_UNTESTE` | Disconnect from and tear down the active play-in-client session. |
| `SkeletalMeshToolset.RemoveSocket` | `NOUVEAU` | Supprimer un connecteur nommé d'un maillage squelettique. |
| `SkeletalMeshToolset.RenameSocket` | `NOUVEAU` | Renommer un connecteur d'un maillage squelettique. |
| `StaticMeshToolset.RemoveCollisions` | `NOUVEAU` | Supprimer toutes les formes de collision d'un maillage statique. |
| `StaticMeshToolset.RemoveLods` | `NOUVEAU` | Supprimer tous les LOD générés automatiquement d'un maillage statique, en conservant uniquement le LOD0. |
| `ValkyrieProject.RemoveReferencedContent` | `NOUVEAU` | Remove a reference to content and unload that content if no other project uses it. The project must be open. D |
| `VerseFieldsToolset.AddVerseField` | `DANGEREUX_UNTESTE` | Adds a new Verse field (variable) to a Widget Blueprint. The field becomes bindable (FieldNotify) and is refle |
| `VerseFieldsToolset.BindWidgetPropertyToVerseField` | `DANGEREUX_UNTESTE` | Binds a widget property to a Verse field on the same Widget Blueprint (the field is the MVVM SelfContext sourc |
| `VerseFieldsToolset.DuplicateVerseField` | `DANGEREUX_UNTESTE` | Duplicates a Verse field under a new name. Recompiles. Not supported during PIE. |
| `VerseFieldsToolset.EditVerseField` | `DANGEREUX_UNTESTE` | Edits an existing Verse field (retype/default/access/mutability). Recompiles. Not supported during PIE. |
| `VerseFieldsToolset.RemoveVerseField` | `DANGEREUX_UNTESTE` | Removes a Verse field by name. Recompiles. Not supported during PIE. |
| `VerseSourceEditorSubsystem.Delete` | `NOUVEAU` | Delete a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseSourceEditorSubsystem.Move` | `NOUVEAU` | Move/rename a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseTagsEditorSubsystem.RemoveActorTags` | `NOUVEAU` | Removes each tag and its descendants, in order, re-adding a directly held tag's parent if it can be added and  |
| `WidgetAnimationToolset.AddWidgetToAnimation` | `DANGEREUX_UNTESTE` | Add a UWidget (or a UPanelSlot with non-null content) as a possessable binding on a widget animation. Returns  |
| `WidgetAnimationToolset.CreateWidgetAnimation` | `DANGEREUX_UNTESTE` | Create a new UWidgetAnimation on a Widget Blueprint and return its summary. The empty FWidgetAnimationInfo ret |
| `WidgetAnimationToolset.RemoveWidgetAnimation` | `DANGEREUX_UNTESTE` | Supprimer une animation d'un blueprint de widget |
| `WidgetAnimationToolset.RemoveWidgetBinding` | `DANGEREUX_UNTESTE` | Supprimer une liaison (par GUID) d'une animation de widget. Supprimer à la fois l'entrée possessible de MovieS |
| `WidgetAnimationToolset.RenameWidgetAnimation` | `DANGEREUX_UNTESTE` | Renommer une animation. NewName ne doit pas entrer en collision avec une animation existante sur le blueprint. |
| `WidgetAnimationToolset.SetWidgetAnimationDisplayLabel` | `DANGEREUX_UNTESTE` | Définir l'étiquette d'affichage destinée à l'utilisateur affichée dans le panneau Animations |
| `WidgetAnimationToolset.SetWidgetAnimationLength` | `DANGEREUX_UNTESTE` | Set the animation playback length in seconds. Updates the MovieScene playback range to [0, LengthSeconds] in t |
| `WidgetBlueprintEditorSubsystem.MoveUIComponent` | `NOUVEAU` | Moves a UI component before or after another component on the same widget. |
| `WidgetBlueprintEditorSubsystem.MoveWidget` | `NOUVEAU` | Moves a widget to a new parent panel at the specified position, within one widget blueprint. Returns updated w |
| `WidgetBlueprintEditorSubsystem.RemoveUIComponent` | `NOUVEAU` | Removes a UI component of the given class from the named widget. |
| `WidgetBlueprintEditorSubsystem.RemoveWidget` | `NOUVEAU` | Removes a widget and its children from the tree. |
| `WidgetBlueprintEditorSubsystem.RenameWidget` | `NOUVEAU` | Renames a widget and updates the references to it. Returns updated widget info, or an empty info (with a scrip |

## À examiner · Autres outils exposés par UEFN (`11_autres_a_trier` — 332 outils)
*Responsable : À classifier manuellement*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `BYOKAuthoringLibrary.Install` | `NOUVEAU` | Install a draft preset as a user override, after the user answers every question the import asks (new provider |
| `BYOKAuthoringLibrary.OpenSettings` | `NOUVEAU` | Open the provider settings, where the user enters an API key. The agent never handles the key. |
| `BYOKAuthoringLibrary.RecordFixture` | `NOUVEAU` | Save a finished live test as a fixture in Saved/BYOK/Fixtures/<provider>.json, so fixture mode can replay it.  |
| `BYOKAuthoringLibrary.StartLiveTest` | `NOUVEAU` | Start a real call to the vendor with the key from settings. The user confirms first, because the vendor may ch |
| `BYOKAuthoringLibrary.Test` | `NOUVEAU` | Run one capability without a vendor and return the trace of every request and response. |
| `BYOKAuthoringLibrary.Validate` | `NOUVEAU` | Validate a draft preset. Writes nothing. Each finding carries a JSON pointer into the draft. Returns {ok, id,  |
| `CanvasCardToolset.AddCard` | `NOUVEAU` | Adds a Card of CardType. An empty FrameGuid gives it a new Frame at X, Y, moved right along that row when the  |
| `CanvasCardToolset.AddCardsFromAssets` | `NOUVEAU` | Adds one Card per asset that can be a Card: a texture or Static Mesh becomes an Asset Card that holds the asse |
| `CanvasCardToolset.AddCardsFromTextFiles` | `NOUVEAU` | Adds one Text Card per .md or .txt file, holding its text and titled with its file name, as dropping the file  |
| `CanvasCardToolset.ApplyCardAction` | `NOUVEAU` | Adds a Card of ActionType after the last of CardGuids, fed by every output of the given Cards. ActionType must |
| `CanvasCardToolset.ChainCards` | `NOUVEAU` | Feeds the displayed output of SourceGuid into an input of TargetGuid, replacing the wire that fed that input b |
| `CanvasCardToolset.IsRestricted` | `NOUVEAU` | Returns JSON {"restricted":bool,"unrestrictedAllowed":bool}, or {"error":...} when the canvas cannot be resolv |
| `CanvasCardToolset.RefineCard` | `NOUVEAU` | Adds a Card that edits CardGuid's displayed output, such as Generate Image for an image or Generate Text for t |
| `CanvasCardToolset.RunCard` | `NOUVEAU` | Runs a Card as the Run button does: in place when it has no output, otherwise as a copy with no output after i |
| `CanvasCardToolset.SaveCardToContent` | `NOUVEAU` | Saves a Card's result as Save to Content does: an image as a Texture2D, a mesh as a StaticMesh with its materi |
| `CanvasCardToolset.SetCardInput` | `NOUVEAU` | Writes Value into an unwired input of an unlocked Card, or an option of a conversion node ListCards lists, in  |
| `CanvasCardToolset.SetCardSetting` | `NOUVEAU` | Writes Value into a setting of an unlocked Card, named as ListCards names it, such as "Config.ServiceName" or  |
| `CanvasToolset.CreateCanvas` | `NOUVEAU` | Create a new UCanvasAsset package at Path/Name. Name is the bare asset name: a '.' in it is refused, not read  |
| `CanvasToolset.DescribeItem` | `NOUVEAU` | Returns JSON describing one existing item as it currently stands: its pins, its editable properties with the o |
| `CanvasToolset.ExportGraph` | `NOUVEAU` | Export the target canvas's graph as Canvas-format JSON. CanvasPath: object path from CreateCanvas; empty = the |
| `CanvasToolset.PromoteResult` | `NOUVEAU` | Copies the item's current durable artifact into the project at DestPath as it is. An image or generated mesh k |
| `CanvasToolset.Run` | `NOUVEAU` | Run specific items in the target canvas asynchronously (CanvasPath: object path from CreateCanvas; empty = the |
| `CanvasToolset.SetArtifactMetadata` | `NOUVEAU` | Writes one metadata value against one artifact, as the tooling writer, undoably. Shape: {"key":...,"artifactId |
| `CaptureManagerIngestTools.IngestCalibration` | `NOUVEAU` | Ingests a standalone camera calibration file (.json) synchronously. Auto-detects OpenCV or Unreal calibration  |
| `CaptureManagerIngestTools.IngestLiveLinkFace` | `NOUVEAU` | Commencer une ingestion asynchrone d'un répertoire de captures LiveLink Face. À utiliser lorsque ScanForTakes  |
| `CaptureManagerIngestTools.IngestMonoVideo` | `NOUVEAU` | Commencer l'ingestion asynchrone d'un fichier vidéo à caméra unique (mono). À utiliser lorsque ScanForTakes si |
| `CaptureManagerIngestTools.IngestStereoVideo` | `NOUVEAU` | Commencer une ingestion asynchrone d'une vidéo à double caméra (stéréo). Les deux chemins doivent être du même |
| `CaptureManagerIngestTools.IngestTakeArchive` | `NOUVEAU` | Commencer une ingestion asynchrone d'une archive de prise (fichier .cptake ou répertoire en contenant un). À u |
| `CaptureManagerIngestTools.ScanForTakes` | `NOUVEAU` | Scans a directory for Capture Manager take content and returns an inventory of what was found. Call this first |
| `ControlRigSequencerEditorLibrary.AddAnimLayerFromSelection` | `NOUVEAU` | Add an anim layer containing the controls and objects selected in Sequencer, adding the Base layer first if th |
| `ControlRigSequencerEditorLibrary.AddAutoBake` | `NOUVEAU` | Configurer les enregistreurs de précalcul automatique pour les séquences d'animation liées sur les liaisons do |
| `ControlRigSequencerEditorLibrary.AddAutoBakeWithAnimSequences` | `NOUVEAU` | Same as AddAutoBake, but links pre-created anim sequences instead of prompting for new ones. No asset creation |
| `ControlRigSequencerEditorLibrary.AddConstraint` | `NOUVEAU` | Add a constraint. When a level sequence is open in Sequencer the constraint is keyed active at the current tim |
| `ControlRigSequencerEditorLibrary.AddConstraintBetween` | `NOUVEAU` | Add a constraint between two objects, creating their transformable handles; the constraint owns the handles. E |
| `ControlRigSequencerEditorLibrary.AddControlRigAvailableSpace` | `NOUVEAU` | Add a space to the end of a control's space picker list, as the level editor's Add Space does. Raises a script |
| `ControlRigSequencerEditorLibrary.AddMirroredControlsToSelection` | `NOUVEAU` | Add the mirrored counterparts of the selected controls to the selection. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.AddSelectedToAnimLayer` | `NOUVEAU` | Add the controls and objects selected in Sequencer to an anim layer, as the panel's Add Selected does. Raises  |
| `ControlRigSequencerEditorLibrary.AddSelectionToSelectionSet` | `NOUVEAU` | Add the controls and actors selected in Sequencer to a selection set. Raises a script error if no level sequen |
| `ControlRigSequencerEditorLibrary.AdjustmentBlendAnimLayer` | `NOUVEAU` | Adjustment blend an anim layer into the Base layer, as the Animation Layers panel's Adjustment Blend does. |
| `ControlRigSequencerEditorLibrary.BakeConstraint` | `NOUVEAU` | Précalculer la contrainte sur les clés en fonction des images transmises. Le sequencer ouvert sera utilisé pou |
| `ControlRigSequencerEditorLibrary.BakeConstraintsWithSettings` | `NOUVEAU` | Bake transform constraints to keys over the frame range in Settings, using the level sequence open in Sequence |
| `ControlRigSequencerEditorLibrary.BakeConstraintsWithSettingsAsync` | `NOUVEAU` | BakeConstraintsWithSettings as an async operation. See BakeConstraintsWithSettings for the parameters. |
| `ControlRigSequencerEditorLibrary.BakeControlRigSpace` | `NOUVEAU` | Bake specified Control Rig Controls to a specified Space based upon the current settings. Every control needs  |
| `ControlRigSequencerEditorLibrary.BakeControlRigSpaceAsync` | `NOUVEAU` | BakeControlRigSpace as an async operation. See BakeControlRigSpace for the parameters. |
| `ControlRigSequencerEditorLibrary.BakeKeys` | `NOUVEAU` | Bake (resample) all keys on the specified control rig section at a fixed display-frame interval. |
| `ControlRigSequencerEditorLibrary.BakeTimeWarp` | `NOUVEAU` | Bake a section's time warp into its keys and remove the time warp |
| `ControlRigSequencerEditorLibrary.BakeToControlRigFromReference` | `NOUVEAU` | Bake the current animation in the binding to a Control Rig track, replacing any existing Control Rig tracks on |
| `ControlRigSequencerEditorLibrary.BakeToControlRigFromReferenceAsync` | `NOUVEAU` | BakeToControlRigFromReference as an async operation. See BakeToControlRigFromReference for the parameters. |
| `ControlRigSequencerEditorLibrary.BatchSetControlTransforms` | `NOUVEAU` | Set from Control transforms for different controls in the specified space at different frames |
| `ControlRigSequencerEditorLibrary.BlendControlRigPoseAsset` | `NOUVEAU` | Blend a Control Rig's selected controls from their current values toward a pose asset, as dragging the Pose Li |
| `ControlRigSequencerEditorLibrary.BlendValuesOnSelected` | `NOUVEAU` | Perform the specified blend operation on the selected keys in the curve editor, or on the selected Control Rig |
| `ControlRigSequencerEditorLibrary.ClearControlRigRotationOrderOverride` | `NOUVEAU` | Clear a control's rotation order override, returning it to the authored order; its keys are re-baked so the ro |
| `ControlRigSequencerEditorLibrary.ClearSelection` | `NOUVEAU` | Clear the Control Rig control selection. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.ClosePoseLibraryTab` | `NOUVEAU` | Closes the Control Rig Pose Library panel. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.CollapseControlRigAnimLayers` | `NOUVEAU` | Collapse and bake all sections and layers on a control rig track to just one section, over the focused sequenc |
| `ControlRigSequencerEditorLibrary.CollapseControlRigAnimLayersWithSettings` | `NOUVEAU` | Collapse and bake all sections and layers on a control rig track to just one section using passed in settings. |
| `ControlRigSequencerEditorLibrary.CollapseControlRigAnimLayersWithSettingsAsync` | `NOUVEAU` | CollapseControlRigAnimLayersWithSettings as an async operation. See CollapseControlRigAnimLayersWithSettings f |
| `ControlRigSequencerEditorLibrary.Compensate` | `NOUVEAU` | Compensate the constrained animation at the specified time so the child keeps its world transform across the c |
| `ControlRigSequencerEditorLibrary.CompensateAll` | `NOUVEAU` | Compensate the constrained animation at every key of the constraint's active channel. |
| `ControlRigSequencerEditorLibrary.ControlRigCopyVectorParameterCurvesToTransform` | `NOUVEAU` | Copy the internal parameter curves from vector control rig curves to transform curves, this is needed if a vec |
| `ControlRigSequencerEditorLibrary.CreateAnimLayersFromSelectedTracks` | `NOUVEAU` | Create anim layers from the rows of the tracks selected in Sequencer, same-named rows share a layer |
| `ControlRigSequencerEditorLibrary.CreateControlRigPoseAsset` | `NOUVEAU` | Create a pose asset from a Control Rig's controls, as the Pose Library's Create Pose does; a unique name is us |
| `ControlRigSequencerEditorLibrary.CreateMirroredSelectionSet` | `NOUVEAU` | Create a selection set with the mirrored control names of an existing set, as the panel's Create Mirror does.  |
| `ControlRigSequencerEditorLibrary.CreateSelectionSetFromSelection` | `NOUVEAU` | Create a selection set from the controls and actors selected in Sequencer, as the Selection Sets panel's Add S |
| `ControlRigSequencerEditorLibrary.ExportAnimSequenceFromSequencer` | `NOUVEAU` | Export the binding's animation to an Anim Sequence, using the level sequence focused in Sequencer. Use this in |
| `ControlRigSequencerEditorLibrary.ExportAnimSequenceFromSequencerAsync` | `NOUVEAU` | ExportAnimSequenceFromSequencer as an async operation. See ExportAnimSequenceFromSequencer for the parameters. |
| `ControlRigSequencerEditorLibrary.ExportSelectionSetsToJson` | `NOUVEAU` | Write every selection set of the focused level sequence to a JSON string, as Export Sets does. Raises a script |
| `ControlRigSequencerEditorLibrary.ExtractAnimLayer` | `NOUVEAU` | Extract the controls/objects currently selected in the editor out of the anim layer at the specified index int |
| `ControlRigSequencerEditorLibrary.FindControlRigTracks` | `NOUVEAU` | Find the Control Rig tracks in a level sequence whose Control Rig comes from the given reference. |
| `ControlRigSequencerEditorLibrary.FindOrCreateControlRigComponentTrack` | `NOUVEAU` | Find or create a Control Rig track for each Control Rig component on the bound actor |
| `ControlRigSequencerEditorLibrary.FindOrCreateControlRigTrackFromReference` | `NOUVEAU` | Find or create a Control Rig Track from a Control Rig asset reference. Handles both the class-based and runtim |
| `ControlRigSequencerEditorLibrary.FrameSelection` | `NOUVEAU` | Frame the viewport on the selected controls. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.HasControlRigPoseInClipboard` | `NOUVEAU` | Whether Animation Mode's pose clipboard holds a saved pose. Raises a script error if Animation Mode is not act |
| `ControlRigSequencerEditorLibrary.HideAllControls` | `NOUVEAU` | Mask out every control on the section so none of them are animated. |
| `ControlRigSequencerEditorLibrary.ImportFBXToControlRigTrack` | `NOUVEAU` | Import FBX animation onto a control rig with the specified track and section. |
| `ControlRigSequencerEditorLibrary.ImportFBXToControlRigTrackAsync` | `NOUVEAU` | ImportFBXToControlRigTrack as an async operation. See ImportFBXToControlRigTrack for the parameters. |
| `ControlRigSequencerEditorLibrary.ImportSelectionSetsFromJson` | `NOUVEAU` | Add the selection sets in a JSON string written by ExportSelectionSetsToJson, as Import Sets does. Raises a sc |
| `ControlRigSequencerEditorLibrary.InvertInputPose` | `NOUVEAU` | Invert Input Pose, this will set layered controls rigs to default pose, for non-layered same as ZeroTransforms |
| `ControlRigSequencerEditorLibrary.IsAnimationModeToolOpen` | `NOUVEAU` | Whether one of Animation Mode's tools is open. Raises a script error if Animation Mode is not active. |
| `ControlRigSequencerEditorLibrary.IsFKControlRig` | `NOUVEAU` | Indique si le squelette de contrôle est un squelette de contrôle CD ou non. |
| `ControlRigSequencerEditorLibrary.IsLayeredControlRig` | `NOUVEAU` | Si le squelette de contrôle est un squelette de contrôle en couches ou non. |
| `ControlRigSequencerEditorLibrary.IsolateLinkedAnimTrack` | `NOUVEAU` | Isoler ou désisoler la piste d'animation liée pour la liaison donnée. Lors de l'isolation : activer la piste d |
| `ControlRigSequencerEditorLibrary.IsolateLinkedAnimTracksForAllBindings` | `NOUVEAU` | Isoler ou désisoler les pistes d'animation liées pour chaque liaison dans la scène de film Sequencer actuellem |
| `ControlRigSequencerEditorLibrary.KeyControlRigSectionWeight` | `NOUVEAU` | Key a Control Rig section's Weight channel at a frame, enabling the Weight channel if the section's mask leave |
| `ControlRigSequencerEditorLibrary.KeyControlRigSectionZeroValue` | `NOUVEAU` | Key every control on a Control Rig section, or only the selected controls, to its zero value at a frame. |
| `ControlRigSequencerEditorLibrary.KeyControls` | `NOUVEAU` | Key the controls on the section at the current Sequencer time, using the values their channels evaluate to at  |
| `ControlRigSequencerEditorLibrary.KeyControlsAtFrames` | `NOUVEAU` | Key the controls on the section at each of the specified times, using the values the section evaluates to at t |
| `ControlRigSequencerEditorLibrary.KeySelectionSet` | `NOUVEAU` | Key a selection set's controls and actors on the actors sets act on, at the current Sequencer time. Raises a s |
| `ControlRigSequencerEditorLibrary.LoadAnimSequenceIntoControlRigSectionWithRange` | `NOUVEAU` | Load anim sequence into this control rig section. For the load dialog's Smart Reduce or Bake reduce types, pas |
| `ControlRigSequencerEditorLibrary.LoadAnimSequenceIntoControlRigSectionWithRangeAsync` | `NOUVEAU` | LoadAnimSequenceIntoControlRigSectionWithRange as an async operation. See LoadAnimSequenceIntoControlRigSectio |
| `ControlRigSequencerEditorLibrary.MakeControlRigReference` | `NOUVEAU` | Make a Control Rig reference from an asset or class path, for use with FindOrCreateControlRigTrackFromReferenc |
| `ControlRigSequencerEditorLibrary.MergeAnimLayersWithSettings` | `NOUVEAU` | Merge specified anim layers into one layer. Will merge onto the anim layer with the lowest index |
| `ControlRigSequencerEditorLibrary.MergeAnimLayersWithSettingsAsync` | `NOUVEAU` | MergeAnimLayersWithSettings as an async operation. See MergeAnimLayersWithSettings for the parameters. |
| `ControlRigSequencerEditorLibrary.MirrorSelectedControls` | `NOUVEAU` | Set the selected controls to the mirror of their counterparts' pose. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.MirrorUnselectedControls` | `NOUVEAU` | Set the unselected counterparts to the mirror of the selected controls' pose. Requires Animation Mode to be ac |
| `ControlRigSequencerEditorLibrary.OpenPoseLibraryTab` | `NOUVEAU` | Opens the Control Rig Pose Library panel. Requires Animation Mode to be active. |
| `ControlRigSequencerEditorLibrary.PasteControlRigPoseAsset` | `NOUVEAU` | Paste a pose asset onto a Control Rig's selected controls, as the Pose Library's Paste Pose and Paste Mirror P |
| `ControlRigSequencerEditorLibrary.PasteControlRigPoseFromClipboard` | `NOUVEAU` | Paste the pose in Animation Mode's pose clipboard onto the selected controls, as Paste Pose and Paste Mirror P |
| `ControlRigSequencerEditorLibrary.RebakeLinkedAnimSequences` | `NOUVEAU` | Export the binding's animation again into every Anim Sequence linked to it, each with its link's settings, as  |
| `ControlRigSequencerEditorLibrary.RebakeLinkedAnimSequencesAsync` | `NOUVEAU` | RebakeLinkedAnimSequences as an async operation; the result holds the number of Anim Sequences re-baked. See R |
| `ControlRigSequencerEditorLibrary.RecreateControlRigWithNewSettings` | `NOUVEAU` | Recreate a control rig track with new settings |
| `ControlRigSequencerEditorLibrary.ReorderAnimLayers` | `NOUVEAU` | Move Anim Layer to new index, this will also change evaluation order |
| `ControlRigSequencerEditorLibrary.ReplaceControlRig` | `NOUVEAU` | Replace the Control Rig on the track with a new Control Rig. Note it will now be owned by the track. When the  |
| `ControlRigSequencerEditorLibrary.ReplaceControlRigFromReference` | `NOUVEAU` | Replace the Control Rig on a Control Rig track with a new rig created from a Control Rig class or asset, as Fi |
| `ControlRigSequencerEditorLibrary.ResetControlRigControlsToDefault` | `NOUVEAU` | Set controls to their initial values at the current Sequencer time, as Anim Details' Reset To Default does; th |
| `ControlRigSequencerEditorLibrary.SaveControlRigPoseToClipboard` | `NOUVEAU` | Save the pose of the selected controls to Animation Mode's pose clipboard, as Save Pose does; with bWholePose, |
| `ControlRigSequencerEditorLibrary.SelectAllControlRigControls` | `NOUVEAU` | Select every control on the Control Rigs in Animation Mode. Raises a script error if Animation Mode is not act |
| `ControlRigSequencerEditorLibrary.SelectAnimLayerObjects` | `NOUVEAU` | Select the controls and objects in an anim layer, as the panel's Select Objects does. Raises a script error if |
| `ControlRigSequencerEditorLibrary.SelectAnimLayerWeightChannel` | `NOUVEAU` | Select an anim layer's weight channels in Sequencer, as the panel's weight button does. Raises a script error  |
| `ControlRigSequencerEditorLibrary.SelectControlRigControls` | `NOUVEAU` | Select or deselect controls on a Control Rig. Selection drives the selection-based functions such as TweenCont |
| `ControlRigSequencerEditorLibrary.SelectControlRigPoseAssetControls` | `NOUVEAU` | Select the controls stored in a pose asset, as the Pose Library's Select Controls does. Raises a script error  |
| `ControlRigSequencerEditorLibrary.SelectControlRigPoseClipboardControls` | `NOUVEAU` | Select the controls in Animation Mode's pose clipboard, as Select Pose and Select Mirror Pose do. Raises a scr |
| `ControlRigSequencerEditorLibrary.SelectMirroredControls` | `NOUVEAU` | Replace the selection with the mirrored counterparts of the selected controls. Requires Animation Mode to be a |
| `ControlRigSequencerEditorLibrary.SelectSelectionSet` | `NOUVEAU` | Select or deselect a selection set's controls and actors on the actors sets act on, as clicking the set does.  |
| `ControlRigSequencerEditorLibrary.SetActorWorldTransform` | `NOUVEAU` | Key an actor's world transform at a frame in the level sequence focused in Sequencer. The key is expressed in  |
| `ControlRigSequencerEditorLibrary.SetActorWorldTransforms` | `NOUVEAU` | Key an actor's world transforms at frames in the level sequence focused in Sequencer, adding a Transform track |
| `ControlRigSequencerEditorLibrary.SetActorWorldTransformsAsync` | `NOUVEAU` | SetActorWorldTransforms as an async operation. See SetActorWorldTransforms for the parameters. |
| `ControlRigSequencerEditorLibrary.SetAnimLayerKey` | `NOUVEAU` | Key an anim layer's current values at the current Sequencer time, on the layer's selected controls and objects |
| `ControlRigSequencerEditorLibrary.SetAnimLayerPassthroughKey` | `NOUVEAU` | Set a passthrough key on an anim layer at the current Sequencer time, on the layer's selected controls and obj |
| `ControlRigSequencerEditorLibrary.SetAnimationModeSettings` | `NOUVEAU` | Set every Animation Mode preference and save them to the user's config. Open viewports update immediately. To  |
| `ControlRigSequencerEditorLibrary.SetAnimationModeToolOpen` | `NOUVEAU` | Open or close one of Animation Mode's tools, as its toolbar button or command does. Raises a script error if A |
| `ControlRigSequencerEditorLibrary.SetConstraintActiveKey` | `NOUVEAU` | Set the constraint active key in the current open Sequencer |
| `ControlRigSequencerEditorLibrary.SetControlRigApplyMode` | `NOUVEAU` | Set the FK Control Rig to apply mode |
| `ControlRigSequencerEditorLibrary.SetControlRigAvailableSpacesOrder` | `NOUVEAU` | Reorder a control's space picker list, as moving spaces up and down in the level editor does. Raises a script  |
| `ControlRigSequencerEditorLibrary.SetControlRigControlsVisible` | `NOUVEAU` | Show or hide a Control Rig's control shapes in the viewport, as Toggle Controls Visibility does for the select |
| `ControlRigSequencerEditorLibrary.SetControlRigLayeredMode` | `NOUVEAU` | Convert the control rig track into absolute or layered rig. This is destructive: non-FK rigs reset their contr |
| `ControlRigSequencerEditorLibrary.SetControlRigOverride` | `NOUVEAU` | Override a control setting on a Control Rig instance, as Anim Details' override view does: with an empty Value |
| `ControlRigSequencerEditorLibrary.SetControlRigPriorityOrder` | `NOUVEAU` | Set the Control Rig track's priority order; tracks with a higher priority evaluate first. Raises a script erro |
| `ControlRigSequencerEditorLibrary.SetControlRigRotationOrderOverride` | `NOUVEAU` | Override a control's rotation order, as the Anim Details rotation order dropdown does: its keys are re-baked i |
| `ControlRigSequencerEditorLibrary.SetControlRigSectionTransformMask` | `NOUVEAU` | Set which transform and weight channels a Control Rig section animates (its Active Channels). Disabled channel |
| `ControlRigSequencerEditorLibrary.SetControlRigSpace` | `NOUVEAU` | Key the Control Rig Space for the Control at the specified time, compensating so the control keeps its world t |
| `ControlRigSequencerEditorLibrary.SetControlRigWorldTransform` | `NOUVEAU` | Set ControlRig Control's World Transform at a specific time |
| `ControlRigSequencerEditorLibrary.SetControlRigWorldTransforms` | `NOUVEAU` | Set ControlRig Control's World Transforms at a specific times. |
| `ControlRigSequencerEditorLibrary.SetControlsMask` | `NOUVEAU` | Set whether the section animates the given controls (bVisible true) or masks them out (false). |
| `ControlRigSequencerEditorLibrary.SetFKControlRigControlsActive` | `NOUVEAU` | Set whether an FK Control Rig animates controls, as its Select Bones To Animate dialog does: inactive controls |
| `ControlRigSequencerEditorLibrary.SetLinkedAnimSequenceSettings` | `NOUVEAU` | Set a linked Anim Sequence's export settings, as Edit in Sequencer's Modify Level Sequence Link Settings does; |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigBool` | `NOUVEAU` | Set ControlRig Control's bool value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigBools` | `NOUVEAU` | Set ControlRig Control's bool values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigEulerTransform` | `NOUVEAU` | Set ControlRig Control's EulerTransform value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigEulerTransforms` | `NOUVEAU` | Set ControlRig Control's EulerTransform values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigFloat` | `NOUVEAU` | Set ControlRig Control's float value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigFloats` | `NOUVEAU` | Set ControlRig Control's float values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigInt` | `NOUVEAU` | Set ControlRig Control's int value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigInts` | `NOUVEAU` | Set ControlRig Control's int values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigPosition` | `NOUVEAU` | Set ControlRig Control's Position value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigPositions` | `NOUVEAU` | Set ControlRig Control's Position values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigRotator` | `NOUVEAU` | Set ControlRig Control's Rotator value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigRotators` | `NOUVEAU` | Set ControlRig Control's Rotator values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigScale` | `NOUVEAU` | Set ControlRig Control's Scale value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigScales` | `NOUVEAU` | Set ControlRig Control's Scale values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigTransform` | `NOUVEAU` | Set ControlRig Control's Transform value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigTransformNoScale` | `NOUVEAU` | Set ControlRig Control's TransformNoScale value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigTransformNoScales` | `NOUVEAU` | Set ControlRig Control's TransformNoScale values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigTransforms` | `NOUVEAU` | Set ControlRig Control's Transform values at specific times |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigVector2D` | `NOUVEAU` | Set ControlRig Control's Vector2D value at specific time |
| `ControlRigSequencerEditorLibrary.SetLocalControlRigVector2Ds` | `NOUVEAU` | Set ControlRig Control's Vector2D values at specific times |
| `ControlRigSequencerEditorLibrary.SetSelectionSetActorActive` | `NOUVEAU` | Mark an actor active or inactive for selection sets, as its checkbox in the panel does. Ignored while sets use |
| `ControlRigSequencerEditorLibrary.SetSelectionSetVisibility` | `NOUVEAU` | Show, hide or isolate a selection set's controls on the actors selected in the viewport, as the set's Hide, Sh |
| `ControlRigSequencerEditorLibrary.ShowAllControls` | `NOUVEAU` | Unmask every control on the section so all of them are animated. |
| `ControlRigSequencerEditorLibrary.ShowAllSelectionSetActorControls` | `NOUVEAU` | Show every control on an actor's Control Rigs, as the actor's Show All in the Selection Sets panel does. Not u |
| `ControlRigSequencerEditorLibrary.SmartReduceSection` | `NOUVEAU` | Perform the Smart Reduce filter over a Control Rig section in the level sequence open in Sequencer. |
| `ControlRigSequencerEditorLibrary.SnapControlRig` | `NOUVEAU` | Peform a Snap operation to snap the children to the parent. |
| `ControlRigSequencerEditorLibrary.SnapControlRigAsync` | `NOUVEAU` | SnapControlRig as an async operation. See SnapControlRig for the parameters. |
| `ControlRigSequencerEditorLibrary.SpaceCompensate` | `NOUVEAU` | Perform compensation for any spaces at the specified time for the specified control rig |
| `ControlRigSequencerEditorLibrary.SpaceCompensateAll` | `NOUVEAU` | Perform compensation for all spaces for the specified control rig |
| `ControlRigSequencerEditorLibrary.TransformControlsAboutPivot` | `NOUVEAU` | Move, rotate or scale Control Rig controls about a pivot, keying them at each frame. At every frame a control' |
| `ControlRigSequencerEditorLibrary.TransformControlsAboutPivotAsync` | `NOUVEAU` | TransformControlsAboutPivot as an async operation. See TransformControlsAboutPivot for the parameters. |
| `ControlRigSequencerEditorLibrary.TweenControlRig` | `NOUVEAU` | Perform a Tween operation on the Control Rig's selected controls at the current Sequencer time. |
| `ControlRigSequencerEditorLibrary.UnlinkAnimSequence` | `NOUVEAU` | Remove the link between a binding and one linked Anim Sequence, on both assets. Raises a script error if the b |
| `ControlRigSequencerEditorLibrary.UpdateControlRigPoseAsset` | `NOUVEAU` | Replace a pose asset's pose with a Control Rig's current values, as the Pose Library's Update Pose does. Raise |
| `ControlRigSequencerEditorLibrary.ZeroTransforms` | `NOUVEAU` | Reset Transforms to default values, usually zero values but which may not be zero if initial values are presen |
| `DataflowScriptingSubsystem.AddComment` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DataflowScriptingSubsystem.AddGraph` | `NOUVEAU` | Adds a sub-graph. Add its "FDataflowSubGraphInputNode" and "FDataflowSubGraphOutputNode" nodes with AddNode, i |
| `DataflowScriptingSubsystem.AddGraphBinding` | `NOUVEAU` | Adds a binding to the signature of a sub-graph: an output pin of its input node (Direction "Input") or an inpu |
| `DataflowScriptingSubsystem.AddLink` | `NOUVEAU` | Links an output pin to an input pin, replacing the input pin's existing link if any, as the graph editor does: |
| `DataflowScriptingSubsystem.AddLinkWithNewPin` | `NOUVEAU` | Adds a pin to a node that supports it (e.g. the input or output node of a sub-graph) for the type of SourcePin |
| `DataflowScriptingSubsystem.AddNode` | `NOUVEAU` | Adds a node. Use AddComment for comments. |
| `DataflowScriptingSubsystem.AddNodePins` | `NOUVEAU` | Adds pins to a node whose FDataflowNodeInfo::bCanAddPins is true, as its "Add Pin" menu does. |
| `DataflowScriptingSubsystem.AddVariable` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DataflowScriptingSubsystem.ClearPreviewVariable` | `NOUVEAU` | Makes the asset use the preview Blueprint's default value of a variable again. |
| `DataflowScriptingSubsystem.ClearVariableOverride` | `NOUVEAU` | Makes the asset use the graph's value of a variable again. |
| `DataflowScriptingSubsystem.CreateAssetWithDataflow` | `NOUVEAU` | Creates an asset generated by an embedded Dataflow graph (e.g. a cloth asset or a geometry collection). Get th |
| `DataflowScriptingSubsystem.CreateDataflow` | `NOUVEAU` | Creates a Dataflow asset with an empty main graph. |
| `DataflowScriptingSubsystem.ExecuteNodeFunction` | `NOUVEAU` | Runs a function of a node, as pressing its button in the details panel does (e.g. "Import"). On a standalone g |
| `DataflowScriptingSubsystem.SetComment` | `NOUVEAU` | Set Comment |
| `DataflowScriptingSubsystem.SetCommentStyle` | `NOUVEAU` | Sets how a comment shows, as its details panel does. |
| `DataflowScriptingSubsystem.SetDataflowFromTemplate` | `NOUVEAU` | Gives an asset a new embedded Dataflow graph, copied from a template, replacing the graph it had. An asset of  |
| `DataflowScriptingSubsystem.SetDataflowTerminal` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DataflowScriptingSubsystem.SetGraphBindingDataType` | `NOUVEAU` | Changes the type of a binding of the signature of a sub-graph, as its details panel does: the links of its pin |
| `DataflowScriptingSubsystem.SetGraphForEach` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DataflowScriptingSubsystem.SetNodePosition` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DataflowScriptingSubsystem.SetPinType` | `NOUVEAU` | Sets the type of an unlinked output pin of any type, as its "Convert to" menu does (e.g. the Result of a math  |
| `DataflowScriptingSubsystem.SetPreviewBlueprint` | `NOUVEAU` | Sets the Blueprint actor class the Dataflow editor previews the graph with (e.g. a character wearing a cloth a |
| `DataflowScriptingSubsystem.SetPreviewVariable` | `NOUVEAU` | Sets, for an asset, a variable of the Blueprint its graph is previewed with (e.g. "SkeletalMesh", the mesh a c |
| `DataflowScriptingSubsystem.SetVariableDataType` | `NOUVEAU` | Set Variable Data Type |
| `DataflowScriptingSubsystem.SetVariableDefaultValue` | `NOUVEAU` | Set Variable Default Value |
| `DataflowScriptingSubsystem.SetVariableOverride` | `NOUVEAU` | Gives a graph variable a value of its own for an asset generated by the graph. |
| `DeformerGraphScriptingSubsystem.AddComment` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.AddComponentBinding` | `NOUVEAU` | Adds a binding to another component of the actor than the one the deformer is applied to. Link a "ComponentBin |
| `DeformerGraphScriptingSubsystem.AddGraph` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.AddGraphBinding` | `NOUVEAU` | Adds a binding to the signature of a sub-graph: a pin on its entry node (input) or return node (output), and o |
| `DeformerGraphScriptingSubsystem.AddKernel` | `NOUVEAU` | Adds a custom compute kernel with no bindings and an empty source. |
| `DeformerGraphScriptingSubsystem.AddKernelBinding` | `NOUVEAU` | Adds a binding and its pin. An input named "Position" gives the source a ReadPosition function, an output a Wr |
| `DeformerGraphScriptingSubsystem.AddKernelInputGroup` | `NOUVEAU` | Adds a secondary input group: inputs read from another component binding than the kernel's primary group, decl |
| `DeformerGraphScriptingSubsystem.AddLink` | `NOUVEAU` | Links an output pin to an input pin, replacing the input pin's existing link if any. |
| `DeformerGraphScriptingSubsystem.AddLinkWithNewPin` | `NOUVEAU` | Adds a pin to a node that supports it (a kernel adds a binding) with the name, type and data domain of SourceP |
| `DeformerGraphScriptingSubsystem.AddLoopBinding` | `NOUVEAU` | Adds a value carried through the loop: an input and an output pin on both loop nodes. |
| `DeformerGraphScriptingSubsystem.AddNode` | `NOUVEAU` | Adds a node. Data interface nodes read from the primary component binding unless a component binding node is l |
| `DeformerGraphScriptingSubsystem.AddResource` | `NOUVEAU` | Adds a resource: a GPU buffer kernels write and read, kept between frames, accessed with "Resource/<Name>", "R |
| `DeformerGraphScriptingSubsystem.AddVariable` | `NOUVEAU` | Adds a variable, set per deformer instance at runtime and read with "Variable/<Name>" nodes. |
| `DeformerGraphScriptingSubsystem.Compile` | `NOUVEAU` | Compiles the graphs and their shaders. Not undoable. Completes once shader compilation has finished. Raises if |
| `DeformerGraphScriptingSubsystem.ConvertSubGraphToFunction` | `NOUVEAU` | Turns a sub-graph into a function graph of the deformer, and the sub-graph node into a node calling it. Functi |
| `DeformerGraphScriptingSubsystem.CreateDeformer` | `NOUVEAU` | Creates a deformer asset with an empty UpdateGraph and the primary component binding. |
| `DeformerGraphScriptingSubsystem.SetBindingDataDomain` | `NOUVEAU` | Sets the data domain of a binding and its pins, which removes the links the new data domain is incompatible wi |
| `DeformerGraphScriptingSubsystem.SetBindingDataType` | `NOUVEAU` | Sets the data type of a binding and its pins, which removes their links. |
| `DeformerGraphScriptingSubsystem.SetComment` | `NOUVEAU` | Set Comment |
| `DeformerGraphScriptingSubsystem.SetComponentBindingSource` | `NOUVEAU` | Changes the kind of component a binding reads from. |
| `DeformerGraphScriptingSubsystem.SetDataInterfaceSetting` | `NOUVEAU` | Sets a setting of a data interface node, as listed in FDeformerGraphNodeInfo::Settings. The node's pins are re |
| `DeformerGraphScriptingSubsystem.SetFunctionSettings` | `NOUVEAU` | Set Function Settings |
| `DeformerGraphScriptingSubsystem.SetKernelAdditionalSources` | `NOUVEAU` | Sets the shader source assets the kernel includes before its own source, e.g. to share HLSL functions between  |
| `DeformerGraphScriptingSubsystem.SetKernelBindingOptions` | `NOUVEAU` | Sets the options of an output binding. |
| `DeformerGraphScriptingSubsystem.SetKernelExecutionDomain` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.SetKernelGroupSize` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.SetKernelName` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.SetKernelSource` | `NOUVEAU` | Sets the HLSL source. Errors in it are only reported by Compile. |
| `DeformerGraphScriptingSubsystem.SetLoopCount` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.SetNodePosition` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DeformerGraphScriptingSubsystem.SetPinValue` | `NOUVEAU` | Sets the value of a pin whose FDeformerGraphPinInfo::bHasValue is true. |
| `DeformerGraphScriptingSubsystem.SetResourceComponentBinding` | `NOUVEAU` | Sets the component binding that sizes a resource, which also resets its data domain to the binding's first exe |
| `DeformerGraphScriptingSubsystem.SetResourceDataDomain` | `NOUVEAU` | Set Resource Data Domain |
| `DeformerGraphScriptingSubsystem.SetResourceDataType` | `NOUVEAU` | Set Resource Data Type |
| `DeformerGraphScriptingSubsystem.SetVariableDataType` | `NOUVEAU` | Changes the type, which resets the default value and removes links the new type cannot keep. |
| `DeformerGraphScriptingSubsystem.SetVariableDefaultValue` | `NOUVEAU` | Hors motif standard (Sequencer/UI/Physics...) |
| `DoodleScriptSubsystem.AddArrow` | `NOUVEAU` | Adds an arrow from Start to End on top of the scene. |
| `DoodleScriptSubsystem.AddEllipse` | `NOUVEAU` | Adds an ellipse on top of the scene. |
| `DoodleScriptSubsystem.AddFreeLine` | `NOUVEAU` | Adds a line along points on top of the scene, like a pen stroke. |
| `DoodleScriptSubsystem.AddLasso` | `NOUVEAU` | Adds a closed shape along points on top of the scene. |
| `DoodleScriptSubsystem.AddLine` | `NOUVEAU` | Adds a straight line on top of the scene. |
| `DoodleScriptSubsystem.AddRectangle` | `NOUVEAU` | Adds a rectangle on top of the scene. |
| `DoodleScriptSubsystem.AddTriangle` | `NOUVEAU` | Adds a triangle on top of the scene. |
| `DoodleScriptSubsystem.ClearScene` | `NOUVEAU` | Removes every primitive and erased part of a scene. |
| `DoodleScriptSubsystem.IsDebugCanvasOpen` | `NOUVEAU` | Returns whether the doodle debug canvas tab is open. |
| `DoodleScriptSubsystem.IsLevelEditorOverlayOpen` | `NOUVEAU` | Returns whether the doodle overlay is open on the active level editor viewport. |
| `DoodleScriptSubsystem.OpenDebugCanvas` | `NOUVEAU` | Opens the doodle debug canvas tab, unless it is open already, and returns its drawing. The drawing is lost whe |
| `DoodleScriptSubsystem.OpenLevelEditorOverlay` | `NOUVEAU` | Opens the doodle overlay on the active level editor viewport, unless it is open already, and returns its drawi |
| `ForgeToolset.OpenPanel` | `NOUVEAU` | Open or focus one Forge panel in its own dockable editor window. |
| `InputToolset.ApplyInput` | `NOUVEAU` | Presses one or more actions/keys together, holds them for DurationSeconds, then releases them, completing one  |
| `InputToolset.IsInputApplied` | `NOUVEAU` | Reports whether each entry is currently active. Only Key reads player input. |
| `MVVMToolset.AddViewCondition` | `NOUVEAU` | Adds a condition to the WidgetBlueprint's View: when the source value changes and compares true against Value  |
| `MVVMToolset.ClearConversionFunctionArgumentPath` | `NOUVEAU` | Supprimer le chemin de propriété lié à une broche d'entrée de la fonction de conversion d'une liaison, en réta |
| `MVVMToolset.SetConversionFunctionArgumentLiteral` | `NOUVEAU` | Définir une valeur littérale sur une broche d'entrée de la fonction de conversion d'une liaison, puis recompil |
| `MVVMToolset.SetEventBindingArgumentLiteral` | `NOUVEAU` | Définir une valeur littérale sur une broche d'entrée d'une liaison d'événement, puis recompiler le blueprint d |
| `MVVMToolset.SetViewConditionOperation` | `NOUVEAU` | Définir la comparaison d'une condition existante, puis compiler le blueprint de widget ; les erreurs de compil |
| `MeshPartitionToolsetSubsystem.IsModifierPreviewBuildPending` | `NOUVEAU` | Returns true while preview work resulting from, or involving, the modifier is unfinished. Poll after mutating  |
| `MetaHumanAnimatorExportTools.ExportPerformanceAnimationSequence` | `NOUVEAU` | Creates and saves a new standalone UAnimSequence from a processed Performance. Use it when a sequence is the r |
| `MetaHumanAnimatorPerformanceTools.GenerateAnimationFromAudio` | `NOUVEAU` | Create, configure, and process a UMetaHumanPerformance from the supplied sound wave with the offline audio sol |
| `MetaHumanAnimatorPerformanceTools.GenerateAnimationFromFootage` | `NOUVEAU` | Create, configure, and process a UMetaHumanPerformance from the supplied footage. Solved animation stays in th |
| `MetaHumanAnimatorPerformanceTools.InspectFootageForPerformance` | `NOUVEAU` | Inspecter les séquences fournies sans créer ni modifier une ressource de performance, charger des modèles de r |
| `MetaHumanAnimatorPerformanceTools.ProcessPerformance` | `NOUVEAU` | Process the supplied existing UMetaHumanPerformance asset in place. Supports both footage-backed and audio-bac |
| `MetaHumanCalibrationTools.GenerateCalibration` | `NOUVEAU` | Solve stereo camera calibration from footage containing a calibration chessboard, creating a UCameraCalibratio |
| `MetaHumanCalibrationTools.ProposeCalibrationFrames` | `NOUVEAU` | Run automatic frame selection over a capture and return the CANDIDATE frames that show the chessboard clearly  |
| `MetaHumanDepthGeneratorTools.GenerateFootageDepth` | `NOUVEAU` | Generate depth frames and assign the resulting depth assets to the supplied capture. The capture must already  |
| `RigMapperAuthoringSubsystem.AddExample` | `NOUVEAU` | Record selected channels of both rigs, including zeros, as one example. On success clear both selections for t |
| `RigMapperAuthoringSubsystem.ClearRigDraftFields` | `NOUVEAU` | Explicitly clear selected draft asset fields. Unlike SetRigDraft, this accepts a field list because empty Sett |
| `RigMapperAuthoringSubsystem.CommitProposal` | `NOUVEAU` | Add the reviewed mapping to the definition's graph as one undo step. Rejected if the graph changed since revie |
| `RigMapperAuthoringSubsystem.ConfigureRigs` | `NOUVEAU` | Build both rigs. Replaces the current rigs and starts a new mapping group (clears examples) only if both rigs  |
| `RigMapperAuthoringSubsystem.ConfigureRigsFromDrafts` | `NOUVEAU` | Start Posing: build both rigs from the Rig Setup drafts (SetRigDraft and the tab's pickers). Same discard cons |
| `RigMapperAuthoringSubsystem.FreezeAnimationFrame` | `NOUVEAU` | Freeze an Animation Frame rig's current frame so its channels can be edited (SetChannelValues, ResetPose). Exa |
| `RigMapperAuthoringSubsystem.RecallExample` | `NOUVEAU` | Recall an example's exact recorded channel selections and full pose on both rigs. A zero-valued selected chann |
| `RigMapperAuthoringSubsystem.ResetPose` | `NOUVEAU` | Return a rig's live pose to its neutral values. Examples and the graph are not affected. |
| `RigMapperAuthoringSubsystem.ResolveRigSetup` | `NOUVEAU` | Fill in the assets attached to a rig's mesh, the same way picking the mesh in the Pose Pairs tab does: its pos |
| `RigMapperAuthoringSubsystem.RevertNeutralToRest` | `NOUVEAU` | Return both neutrals to the rigs' rest poses. Only before the first example. Live poses are unchanged. |
| `RigMapperAuthoringSubsystem.ReviewProposal` | `NOUVEAU` | Fit a mapping to the examples and show its result next to the desired target. The graph does not change; Propo |
| `RigMapperAuthoringSubsystem.SampleAnimationFrame` | `NOUVEAU` | Sample an Animation Frame rig at a new time without reconfiguring. Examples are kept; channel selections and m |
| `RigMapperAuthoringSubsystem.SetChannelValues` | `NOUVEAU` | Pose one rig: set several channels at once and evaluate the rig once. Every value is checked first; if any is  |
| `RigMapperAuthoringSubsystem.SetChannelsIncluded` | `NOUVEAU` | Select channels to record in the next example, independently of their values. Selected zeros are recorded; uns |
| `RigMapperAuthoringSubsystem.SetCurrentPoseAsNeutral` | `NOUVEAU` | Make the current source and target poses the neutral that examples are measured from. Only before the first ex |
| `RigMapperAuthoringSubsystem.SetMappingLabel` | `NOUVEAU` | Set the mapping name used for the graph nodes a commit generates; read back as GetSession.MappingLabel. |
| `RigMapperAuthoringSubsystem.SetMixerWeights` | `NOUVEAU` | Set manual blend (mixer) weights on source channels, read back as ListChannels(bSource=true).MixerWeight. Used |
| `RigMapperAuthoringSubsystem.SetRigDraft` | `NOUVEAU` | Fill part of the Pose Pairs tab's Rig Setup for one rig without configuring it. The user (or a later call) com |
| `RigMapperAuthoringSubsystem.SetRule` | `NOUVEAU` | Choose independent fitting or manual blend weights. CombinedExpression is rejected unless at least one target  |
| `RigMapperAuthoringSubsystem.StartNewExample` | `NOUVEAU` | Clear both draft channel selections for a new example. Keep live poses and recorded examples. Keep the reviewe |
| `RigMapperAuthoringSubsystem.StartNewMappingGroup` | `NOUVEAU` | Start a new mapping group: reset all source and target channel values to their current neutral and clear examp |
| `RigMapperAuthoringSubsystem.SuggestChannelMatches` | `NOUVEAU` | Propose target channels for source channels by name similarity (the Cross-Rig semantic matcher). Names only: a |
| `RigMapperAuthoringSubsystem.SuggestChannelMatchesWithConfig` | `NOUVEAU` | SuggestChannelMatches with every matcher setting: extra aliases and noise tokens for unfamiliar rig vocabulari |
| `RigMapperAuthoringSubsystem.UpdateExample` | `NOUVEAU` | Replace the named example's selected fitting evidence and complete replay/settings with the current checked ch |
| `RigMapperDefinitionService.DescribeDefinition` | `NOUVEAU` | Compact JSON summary of the current authoring state (types, inputs, payload, unconnected ends). |
| `RigMapperDefinitionService.EvaluateDefinition` | `NOUVEAU` | Evaluate named sample inputs against the current unsaved graph (or the saved definition). Does not dirty the p |
| `RigMapperDefinitionService.ValidateDefinition` | `NOUVEAU` | Validate the current unsaved state. With an editor graph the scratch compilation of the graph is validated, so |
| `RigMapperDefinitionService.ValidateLinkedDefinitions` | `NOUVEAU` | Full diagnostics for a linked definition chain: every source definition, each layer's outputs against the next |
| `RigMapperGraphService.AddComment` | `NOUVEAU` | Add a comment box, as one undo step. Visual only. With EncloseNames it is sized around those nodes; otherwise  |
| `RigMapperGraphService.AddNode` | `NOUVEAU` | Add a node. An empty Name generates a unique name; unset position uses the next free slot. |
| `RigMapperGraphService.ApplyPatchBatch` | `NOUVEAU` | Apply several edits as one undo step. The whole batch is staged first: if any patch fails, nothing changes and |
| `RigMapperGraphService.ClearFocus` | `NOUVEAU` | Leave Focus Connected Nodes mode in the open editor. Fails if the editor or its graph tab is not open; succeed |
| `RigMapperGraphService.Connect` | `NOUVEAU` | Connect FromName's output into ToName. InputIndex -1 appends a new pin on WeightedSum/MathOp/Multiply; SDK/Out |
| `RigMapperGraphService.Disconnect` | `NOUVEAU` | Break every link on input pin InputIndex of the named node. |
| `RigMapperGraphService.FocusNode` | `NOUVEAU` | Focus the named node and its connected chain in the open definition editor (the graph's Focus Connected Nodes  |
| `RigMapperGraphService.LayoutNodes` | `NOUVEAU` | Auto-arrange the graph, as one undo step. Visual only; does not change the definition mapping. Without an open |
| `RigMapperGraphService.RefreshPreview` | `NOUVEAU` | Recompile the preview from the current graph, like the Preview tab's Refresh button. Needed after edits the pr |
| `RigMapperGraphService.SelectNodes` | `NOUVEAU` | Select nodes in the open definition editor, framing the result. Fails without changing the live selection if t |
| `RigMapperGraphService.SetMathOp` | `NOUVEAU` | Replace a MathOp's operation and ordered operands. An empty operand name means a constant. |
| `RigMapperGraphService.SetNodePosition` | `NOUVEAU` | Move a node. Visual only; does not change the definition mapping. X and Y must be finite and within +/-1677721 |
| `RigMapperGraphService.SetPreviewAnimation` | `NOUVEAU` | Set the animation the open definition editor's preview plays on the source rig. |
| `RigMapperGraphService.SetPreviewIsolate` | `NOUVEAU` | Turn isolate on or off. Isolate pauses playback and drives the nodes currently selected in the graph (see Sele |
| `RigMapperGraphService.SetPreviewIsolateValue` | `NOUVEAU` | Set the value isolate drives the selected inputs to, like the Preview tab's isolate slider. Allowed while isol |
| `RigMapperGraphService.SetPreviewPlaying` | `NOUVEAU` | Start or pause preview playback. Starting playback turns isolate off. |
| `RigMapperGraphService.SetPreviewPosition` | `NOUVEAU` | Pause preview playback and scrub to TimeSeconds (clamped to the animation), evaluating immediately. |
| `RigMapperGraphService.SetSdkKeys` | `NOUVEAU` | Replace an SDK's keys (at least two, finite, unique In values). |
| `RigMapperGraphService.SetWeightedSum` | `NOUVEAU` | Replace a WeightedSum's ordered inputs (and optionally its range), relinking pins to match. |
| `RigMapperGraphService.UpdateComment` | `NOUVEAU` | Change a comment's text, bounds or enclosed nodes, as one undo step. Visual only, like AddComment. Enclosing n |
| `SequencerToolsFunctionLibrary.ExportAnimSequence` | `NOUVEAU` | Export Passed in Binding as an Anim Sequence. Note use this when you want to export without an open Level Sequ |
| `SequencerToolsFunctionLibrary.ImportLevelSequenceFBX` | `NOUVEAU` | Import animation and cameras from an FBX file onto bindings of a level sequence, as one undoable transaction.  |
| `SequencerToolsFunctionLibrary.LinkAnimSequence` | `NOUVEAU` | Links a LevelSequence's SkeletalMesh binding to an existing anim sequence. Both assets must be writable, and t |
| `ValkyrieProject.AddReferencedContent` | `NOUVEAU` | Add a reference to content by Verse path, then download and load that content. The project must be open. Conte |
| `ValkyrieProject.CancelReferencedContentLoading` | `NOUVEAU` | Cancel references being added by AddReferencedContent. A canceled reference is removed from the project. |
| `ValkyrieProjectManager.CloseProject` | `NOUVEAU` | Close the current project and return to the home screen. Unsaved asset changes are not saved first. Refused wh |
| `ValkyrieProjectManager.CreateProject` | `NOUVEAU` | Create a new project and, by default, open it. Refused while a play-in-client session is connected, if the edi |
| `ValkyrieProjectManager.IsClosingProject` | `NOUVEAU` | Returns whether we're in the process of closing a project |
| `ValkyrieProjectManager.IsCreatingProject` | `NOUVEAU` | Returns whether we're in the process of creating a project (also true while the project is opening post-creati |
| `ValkyrieProjectManager.IsOpeningProject` | `NOUVEAU` | Returns whether we're in the process of opening a project |
| `ValkyrieProjectManager.OpenProject` | `NOUVEAU` | Open a project as the main project. If the project is already open with the same fork, completes at once witho |
| `ValkyrieProjectManager.ReloadProject` | `NOUVEAU` | Close and reopen the main project. |
| `ValkyrieProjectSize.FetchProjectSizeStats` | `NOUVEAU` | The size of the open project, as shown in the Project Size tab: upload and download sizes of every module the  |
| `WidgetBlueprintEditorSubsystem.AddUIComponent` | `NOUVEAU` | Adds a UI component of the given class to the named widget. |
| `WidgetBlueprintEditorSubsystem.CreateAndAddWidget` | `NOUVEAU` | Adds a widget to the tree at the specified position. When ParentWidget is null and no root exists, the new wid |
| `WidgetBlueprintEditorSubsystem.SetNamedSlotContent` | `NOUVEAU` | Moves or adds content for a named slot. Use this to set new widget based on WidgetClass or attempt to find a w |
| `WidgetBlueprintEditorSubsystem.WrapWidgets` | `NOUVEAU` | Wraps one or more widgets in a new panel widget of the specified class. Only the root-most widgets in the sele |
| `WidgetFinderSubsystem.Query` | `NOUVEAU` | Locate live Slate widgets with a query, whose grammar GetQuerySyntax returns. Needs a running service. Check b |
| `WidgetFinderSubsystem.StartService` | `NOUVEAU` | Begin mirroring the live Slate widget tree into the store, so Query/Highlight/WaitForQuery can work. The servi |
| `WidgetFinderSubsystem.StopService` | `NOUVEAU` | Stop mirroring and empty the store, ending the scanning cost. Pending WaitForQuery calls fail at once, and the |
| `WidgetFinderSubsystem.WaitForQuery` | `NOUVEAU` | Wait, without polling, until a query's raw match count meets Comparison/Threshold, then return the matches. Pr |
| `WidgetStaticAnalysisToolset.DescribeWidget` | `NOUVEAU` | Description structurée complète de chaque widget de l’arborescence (ou du sous-arbre dont StartWidget est la r |

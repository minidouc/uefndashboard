# Répartition des commandes MCP UEFN par besoin & étape

- **Date de sonde :** `2026-12-01T10:12:46Z`
- **Mode :** `live_uefn_mcp` (`http://127.0.0.1:8000/mcp`)
- **Total :** **858 outils** répartis sur **63 toolsets**
- **Diff vs octobre 2026 :** `+652` nouveaux · `-182` disparus

## Changements détectés depuis octobre 2026
- **Nouveaux outils (652) :** `AIAssistantToolset.GetDockedContext`, `AIAssistantToolset.GetProjectContext`, `ActorToolset.AddComponent`, `ActorToolset.AddTag`, `ActorToolset.Diff`, `ActorToolset.GetActorBounds`, `ActorToolset.GetActorTransform`, `ActorToolset.GetCanonicalActorState`, `ActorToolset.GetComponentActor`, `ActorToolset.GetComponentTransform`, `ActorToolset.GetComponents`, `ActorToolset.GetLabel`, `ActorToolset.GetParentComponent`, `ActorToolset.GetRootComponent`, `ActorToolset.GetTags`, `ActorToolset.HasTag`, `ActorToolset.LookAt`, `ActorToolset.RemoveComponent`, `ActorToolset.RemoveTag`, `ActorToolset.SetActorTransform`, `ActorToolset.SetComponentTransform`, `ActorToolset.SetLabel`, `ActorToolset.SetParentComponent`, `AgentSkillToolset.CreateSkill`, `AgentSkillToolset.GetSkills`, `AgentSkillToolset.ListSkills`, `AgentSkillToolset.UpdateSkill`, `AssetToolset.AddUserAssetTags`, `AssetToolset.CreateFolder`, `AssetToolset.Delete`, `AssetToolset.Duplicate`, `AssetToolset.Exists`, `AssetToolset.FindAssets`, `AssetToolset.FixUpRedirectors`, `AssetToolset.GetAssetClass`, `AssetToolset.GetAssetContentRoots`, `AssetToolset.GetAssetTags`, `AssetToolset.GetDependencies`, `AssetToolset.GetMetadataTags`, `AssetToolset.GetReferencers`
- **Outils disparus (182) :** `ActorTools.add_component`, `ActorTools.add_tag`, `ActorTools.diff`, `ActorTools.get_actor_bounds`, `ActorTools.get_actor_transform`, `ActorTools.get_component_actor`, `ActorTools.get_components`, `ActorTools.get_label`, `ActorTools.get_parent_component`, `ActorTools.get_root_component`, `ActorTools.get_tags`, `ActorTools.has_tag`, `ActorTools.look_at`, `ActorTools.remove_component`, `ActorTools.remove_tag`, `ActorTools.set_actor_transform`, `ActorTools.set_label`, `ActorTools.set_parent_component`, `AssetTools.create_folder`, `AssetTools.delete`, `AssetTools.duplicate`, `AssetTools.exists`, `AssetTools.find_assets`, `AssetTools.get_asset_class`, `AssetTools.get_asset_tags`, `AssetTools.get_dependencies`, `AssetTools.get_metadata_tags`, `AssetTools.get_referencers`, `AssetTools.is_dirty`, `AssetTools.list_folders`, `AssetTools.load_asset`, `AssetTools.move`, `AssetTools.reload_asset`, `AssetTools.save_assets`, `AssetTools.update_metadata_tags`, `CurveTableTools.add_key`, `CurveTableTools.add_row`, `CurveTableTools.create`, `CurveTableTools.diff`, `CurveTableTools.get_keys`

## Synthèse par besoin

| Catégorie | Étape / Besoin | Utilisé par | Nb outils |
| --- | --- | --- | ---: |
| `01_session_etat_editeur` | Phase 0/3 · Session, Preflight & État éditeur | Orchestrateur / Scripts preflight | **58** |
| `02_lecture_scene_relecture` | Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) | Scripts vérification & Validateurs | **166** |
| `03_pose_geometrie_graybox` | Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) | Outbox / Scripts pose | **53** |
| `04_assets_catalogue_import` | Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures | Outbox / Phase 5 Vrais objets | **86** |
| `05_devices_gameplay` | Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay | Game Designer / Outbox | **35** |
| `06_verse_code_build` | Phase 2A/3/5/7 · Code Verse, Compilation & Editables | Programmeur Verse / Scripts | **8** |
| `07_materiaux_lumiere_captures` | Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles | DA / Critique / Finitions | **122** |
| `08_persistance_save_rollback` | Toutes phases · Persistance (Save, is_dirty) & Rollback | Outbox / Sécurité | **10** |
| `09_memoire_perf_terrain` | Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape) | Optimisation / Audit | **28** |
| `10_dangereux_ou_interdits` | BLOQUÉ · Outils dangereux / destructifs / interdits | Coupe-circuit (ne jamais appeler sans humain) | **126** |
| `11_autres_a_trier` | À examiner · Autres outils exposés par UEFN | À classifier manuellement | **166** |

## Phase 0/3 · Session, Preflight & État éditeur (`01_session_etat_editeur` — 58 outils)
*Responsable : Orchestrateur / Scripts preflight*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `AIAssistantToolset.GetDockedContext` | `NOUVEAU` | Renvoyer la disposition des onglets de l'UE et le contexte de l'éditeur dans la fenêtre hébergeant l'assistant |
| `AIAssistantToolset.GetProjectContext` | `NOUVEAU` | Renvoyer des informations importantes sur le projet actuel et/ou l'utilisateur actuel |
| `AgentSkillToolset.CreateSkill` | `NOUVEAU` | Créer une nouvelle AgentSkill. Cette fonction doit être appelée UNIQUEMENT après avoir obtenu une instruction  |
| `AgentSkillToolset.GetSkills` | `NOUVEAU` | Renvoyer des informations détaillées sur un ensemble spécifique d'AgentSkills. |
| `AgentSkillToolset.ListSkills` | `NOUVEAU` | Obtenir un résumé de tous les AgentSkills du projet. |
| `AgentSkillToolset.UpdateSkill` | `NOUVEAU` | Mettre à jour une AgentSkill existante. Cette fonction doit être appelée UNIQUEMENT après avoir obtenu une ins |
| `BeaconClientsToolset.ListClients` | `NOUVEAU` | Lists the connected game clients that beacon-routed tools can run on. Use a client's uniqueId as the client_id |
| `EditorAppToolset.AddAssetsToCollection` | `VERIFIE` | Ajouter des ressources à la collection spécifiée. |
| `EditorAppToolset.CreateCollection` | `VERIFIE` | Créer une nouvelle collection statique. |
| `EditorAppToolset.ExitEditor` | `NOUVEAU` | Demander la fermeture de l'application de l'éditeur. Mettre la demande en file d'attente pour le prochain tick |
| `EditorAppToolset.FocusOnActors` | `INCONNU` | Repositionner la caméra de l'éditeur de niveau pour faire le focus sur les acteurs spécifiés. Ne peut pas être |
| `EditorAppToolset.GetActiveEditorModes` | `VERIFIE` | Renvoyer les identifiants des modes d’éditeur actuellement actifs. Plus d’un mode peut être actif à la fois ;  |
| `EditorAppToolset.GetAssetEditorSelection` | `NOUVEAU` | Obtenir la sélection dans l'éditeur de la ressource donnée (p. ex. les nœuds de graphe sélectionnés dans un éd |
| `EditorAppToolset.GetAssetThumbnails` | `VERIFIE` | Returns the assets' existing cached thumbnails (the images the Content Browser shows) without loading or rende |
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
| `LevelToolset.GetCurrentLevel` | `NOUVEAU` | Renvoyer le chemin vers la ressource du niveau actuel. |
| `LogsToolset.GetLogCategories` | `VERIFIE` | Renvoyer une liste triée des catégories de journaux. |
| `LogsToolset.GetLogEntries` | `VERIFIE` | Renvoyer les entrées de registre d'un fichier de registre Lit par défaut le fichier de registre de la session  |
| `LogsToolset.GetVerbosity` | `VERIFIE` | Renvoyer le niveau de verbosité actuel pour une catégorie de journal. |
| `LogsToolset.SetVerbosity` | `VERIFIE` | Définir le niveau de verbosité d'une catégorie de journal. |
| `ProgrammaticToolset.execute_tool_script` | `VERIFIE` | Execute a Python script against the toolset APIs.  Use this to batch multiple tool calls into a single script  |
| `ProgrammaticToolset.get_execution_environment` | `VERIFIE` | Get details about execution environment.  This includes instructions on how to write scripts, and constraints, |
| `PythonScriptingTools.get_symbol` | `NOUVEAU` | Returns the definition of a class, function, method, or property from the stub.  Pass a top-level name ('Edito |
| `PythonScriptingTools.grep_stubs` | `NOUVEAU` | Searches the Unreal Python API stub for lines matching a pattern, anywhere.  A plain text search over every li |
| `PythonScriptingTools.read_me` | `NOUVEAU` | Usage instructions for execute_python. Call this once per conversation before using execute_python.  Explains  |
| `PythonScriptingTools.search_symbols` | `NOUVEAU` | Searches the Unreal Python API stub for class, function, method, and property definitions.  Matches the patter |
| `SessionToolset.GetClientLogEntries` | `INCONNU` | Search the log of the launched play-in-client client for a pattern, case-insensitively, by regex. It holds cli |
| `SessionToolset.GetGameState` | `VERIFIE` | Get the state of the in-game match on the connected server. |
| `SessionToolset.GetSessionStatus` | `VERIFIE` | Get the connection status of the play-in-client session. |
| `UMGDebugToolSet.ClearWidgetLifetimeLog` | `NOUVEAU` | Ignorer tous les événements capturés. |
| `UMGDebugToolSet.GetWidgetLifetimeLogStatus` | `NOUVEAU` | Renvoyer si l’enregistrement est en cours, ainsi que le nombre d’événements conservés et ceux abandonnés. |
| `UMGDebugToolSet.ShowWidgetLifetimeLogWindow` | `NOUVEAU` | Ouvrir l’onglet de l’éditeur du journal de durée de vie des widgets ou l’affiche au premier plan, ce qui prése |
| `UMGDebugToolSet.StartWidgetLifetimeLogging` | `NOUVEAU` | Lancer l’enregistrement des événements construits, détruits et reconstruits pour chaque widget utilisateur, en |
| `UMGDebugToolSet.StopWidgetLifetimeLogging` | `NOUVEAU` | Arrêter l’enregistrement Les événements capturés restent interrogeables jusqu’à l’appel de ClearWidgetLifetime |
| `ValkyriePythonToolset.EnablePythonForMainProject` | `NOUVEAU` | Enables the main UEFN project's Python setting and saves its local Python preference as enabled. Allows projec |
| `ValkyriePythonToolset.IsPythonReadyForMainProject` | `NOUVEAU` | Éditeur / Session / Logs / Skills |

## Toutes phases · Lecture scène, Acteurs & Relecture (Preuves) (`02_lecture_scene_relecture` — 166 outils)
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
| `ActorToolset.GetTags` | `NOUVEAU` | Renvoyer la liste des balises sur un acteur. |
| `ActorToolset.HasTag` | `NOUVEAU` | Renvoyer si un acteur possède une balise spécifique. |
| `ActorToolset.LookAt` | `NOUVEAU` | Faire pivoter un acteur afin que son vecteur avant pointe vers une position dans l'espace du monde. |
| `ActorToolset.SetComponentTransform` | `NOUVEAU` | Mettre à jour la position, la rotation et/ou l'échelle d'un composant de scène. Tout élément non fourni conser |
| `ActorToolset.SetParentComponent` | `NOUVEAU` | Définir le parent du composant de scène spécifié.  Pour les acteurs Blueprint, transmettre un composant comme  |
| `EntityToolset.AddComponent` | `VERIFIE` | Attach a component to a Verse entity. |
| `EntityToolset.CreateEntity` | `VERIFIE` | Create a Verse entity in the current editor scene. |
| `EntityToolset.FindEntities` | `VERIFIE` | Find Verse entities in the current editor scene, optionally scoped and filtered. |
| `EntityToolset.GetComponentProperty` | `VERIFIE` | Read a component's editable property value, by its friendly Verse name. |
| `EntityToolset.GetComponents` | `VERIFIE` | List the components attached to a Verse entity. |
| `EntityToolset.GetEntityTransform` | `VERIFIE` | Get a Verse entity's world transform. |
| `EntityToolset.ListComponentClasses` | `VERIFIE` | List the concrete Verse component classes that can be attached (verse::component subclasses), optionally filte |
| `EntityToolset.ListComponentProperties` | `VERIFIE` | List a Verse component's editable properties. |
| `EntityToolset.ListEntityClasses` | `VERIFIE` | List the concrete Verse entity classes that can be instantiated (verse::entity subclasses), optionally filtere |
| `EntityToolset.ReparentEntity` | `NOUVEAU` | Move a Verse entity under a different parent, keeping its identity and world transform. |
| `EntityToolset.SetComponentProperty` | `VERIFIE` | Write one property on a component, by its friendly Verse name. |
| `EntityToolset.SetEntityTransform` | `VERIFIE` | Set a Verse entity's world transform (adds a transform component if it has none). |
| `LevelToolset.AddActorsToDataLayer` | `NOUVEAU` | Ajouter des acteurs à une couche de données et créer son instance dans le monde actuel si elle n'en possède pa |
| `LevelToolset.CreateDataLayerAsset` | `NOUVEAU` | Créer une ressource de couche de données dans le navigateur de contenu.  Une ressource de couche de données pe |
| `LevelToolset.CreateLevel` | `NOUVEAU` | Créer une ressource de niveau vide et l'ouvrir dans l'éditeur. |
| `LevelToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux packs de ressources de scène, chacun étant censé contenir |
| `LevelToolset.FindActors` | `NOUVEAU` | Rechercher dans la scène les acteurs qui correspondent à des critères spécifiques. |
| `LevelToolset.GetActorAssetPath` | `NOUVEAU` | Renvoyer le chemin de contenu qui identifie cet acteur sur le disque. |
| `LevelToolset.GetActorsInDataLayer` | `NOUVEAU` | Renvoyer les descripteurs pour les acteurs chargés attribués à une couche de données |
| `LevelToolset.GetActorsInFolder` | `NOUVEAU` | Renvoyer les descripteurs pour les acteurs du dossier spécifié dans l'organiseur. |
| `LevelToolset.GetCollisionChannels` | `NOUVEAU` | Renvoyer tous les canaux de collision disponibles pour FindActors. |
| `LevelToolset.GetDataLayers` | `NOUVEAU` | Renvoyer les instances de couches de données du monde actuel. |
| `LevelToolset.GetFolders` | `NOUVEAU` | Renvoyer tous les chemins de dossiers actuellement utilisés dans l'organiseur.  Inclut tous les chemins des do |
| `LevelToolset.IsActorHidden` | `NOUVEAU` | Indiquer si l'acteur est masqué dans le hublot de l'éditeur et dans l'organiseur. |
| `LevelToolset.LoadActors` | `NOUVEAU` | Charger les acteurs décrits par les descripteurs donnés dans l'éditeur et les renvoyer. |
| `LevelToolset.LoadLevel` | `NOUVEAU` | Charger un niveau dans l'éditeur. |
| `LevelToolset.TraceWorld` | `NOUVEAU` | Tracer une ligne à travers le monde et renvoyer la distance à la première collision. |
| `LevelToolset.UnloadActors` | `NOUVEAU` | Décharger les acteurs World Partition précédemment chargés de l'éditeur. |
| `MVVMToolset.GetWidgetViewConfig` | `INCONNU` | Renvoyer la configuration de la vue MVVM. |
| `MVVMToolset.ListBindableWidgetProperties` | `INCONNU` | Répertorier les chemins de propriétés pouvant être liés sur un widget (candidats comme source/destination de l |
| `MVVMToolset.ListBindingConversionOptions` | `NOUVEAU` | Indique si SourcePropertyPath et DestinationPropertyPath sont liées directement, et/ou quelles fonctions de co |
| `MVVMToolset.ListClassBindableFields` | `NOUVEAU` | Répertorier chaque champ sur une classe cible valide comme source ou destination de liaison MVVM. |
| `MVVMToolset.ListConversionFunctions` | `INCONNU` | Répertorier les fonctions de conversion disponibles pour un blueprint de widget qui lient une propriété source |
| `MVVMToolset.ListPropertyPathBindableFields` | `NOUVEAU` | Analyser PropertyPath dans le contexte défini par Context et fournir une description du champ correspondant. C |
| `MVVMToolset.ListViewConditions` | `NOUVEAU` | Répertorier toutes les conditions dans la vue du blueprint de widget. |
| `MVVMToolset.ListViewModels` | `VERIFIE` | Répertorier tous les ViewModel sous le chemin de recherche |
| `MVVMToolset.ListWidgetViewBindings` | `INCONNU` | Répertorier toutes les liaisons de vue du WidgetBlueprint (y compris les fonctions de conversion possibles). |
| `MVVMToolset.ListWidgetViewEventBindings` | `NOUVEAU` | Répertorier toutes les liaisons d'événements actuellement configurées dans la vue du WidgetBlueprint, ainsi qu |
| `MVVMToolset.ListWidgetViewEvents` | `INCONNU` | Répertoriez les propriétés d'événement disponibles pour un WidgetBlueprint (c'est-à-dire un délégué de multidi |
| `MVVMToolset.ListWidgetViewModels` | `INCONNU` | Répertorier tous les modèles de vue utilisés par un blueprint de widget |
| `MVVMToolset.SetWidgetViewBindingEnabled` | `NOUVEAU` | Modifier les indicateurs d'activation et de compilation d'une liaison de vue de widget existante. |
| `ObjectToolset.GetClass` | `NOUVEAU` | Renvoyer la classe d'un objet Unreal, en résolvant un blueprint en sa classe générée et en renvoyant une class |
| `ObjectToolset.GetProperties` | `NOUVEAU` | Renvoyer les valeurs d'une ou plusieurs propriétés d'un objet. |
| `ObjectToolset.ListProperties` | `NOUVEAU` | Renvoyer les propriétés d'un objet : les noms par défaut ou un schéma JSON avec des types et descriptions lors |
| `ObjectToolset.ResetProperties` | `NOUVEAU` | Réinitialiser une ou plusieurs propriétés d'un objet à leurs valeurs par défaut en supprimant tous les remplac |
| `ObjectToolset.SearchSubclasses` | `NOUVEAU` | Rechercher toutes les sous-classes d'une classe donnée. |
| `ObjectToolset.SetProperties` | `NOUVEAU` | Définir les valeurs des propriétés sur un objet. |
| `SequencerConditionTools.get_section_condition` | `NOUVEAU` | Get the condition on a section.  Returns the class path of the condition, or an empty string if no condition i |
| `SequencerConditionTools.get_track_condition` | `NOUVEAU` | Get the track-level condition. |
| `SequencerConditionTools.get_track_row_condition` | `NOUVEAU` | Get the condition on a specific track row. |
| `SequencerControlRigTools.get_actor_transform_at_frame` | `NOUVEAU` | Get an actor's world transform at a specific frame.  Finds the actor by name in the current editor world. |
| `SequencerControlRigTools.get_anim_layers` | `NOUVEAU` | Get all animation layers from the active Sequencer. |
| `SequencerControlRigTools.get_anim_mode_settings` | `NOUVEAU` | Read the Animation Mode editor display preferences.  These are user preferences that persist across sequences  |
| `SequencerControlRigTools.get_bool` | `NOUVEAU` | Get a bool control value at a specific frame. |
| `SequencerControlRigTools.get_control_rigs` | `NOUVEAU` | Get all Control Rigs currently in the sequence.  Returns proxy objects with track and rig references. |
| `SequencerControlRigTools.get_controls_info` | `NOUVEAU` | Get all controls on a Control Rig with their names and types.  Returns a list of controls with name and type s |
| `SequencerControlRigTools.get_controls_mask` | `NOUVEAU` | Check if a control is visible (unmasked) on a section. |
| `SequencerControlRigTools.get_euler_transform` | `NOUVEAU` | Get an EulerTransform control value at a specific frame. |
| `SequencerControlRigTools.get_float` | `NOUVEAU` | Get a float control value at a specific frame. |
| `SequencerControlRigTools.get_int` | `NOUVEAU` | Get an integer control value at a specific frame. |
| `SequencerControlRigTools.get_position` | `NOUVEAU` | Get a position control value at a specific frame. |
| `SequencerControlRigTools.get_priority_order` | `NOUVEAU` | Get the evaluation priority order of a Control Rig track. |
| `SequencerControlRigTools.get_rotator` | `NOUVEAU` | Get a rotator control value at a specific frame. |
| `SequencerControlRigTools.get_scale` | `NOUVEAU` | Get a scale control value at a specific frame. |
| `SequencerControlRigTools.get_selected_controls` | `NOUVEAU` | Get the currently selected controls on a Control Rig. |
| `SequencerControlRigTools.get_transform` | `NOUVEAU` | Get the transform value of a Control Rig control at a frame.  Automatically detects whether the control is a T |
| `SequencerControlRigTools.get_vector2d` | `NOUVEAU` | Get a Vector2D control value at a specific frame. |
| `SequencerControlRigTools.get_world_transform` | `NOUVEAU` | Get a control's world-space transform at a specific frame. |
| `SequencerCustomBindingTools.get_custom_binding_objects` | `NOUVEAU` | Get the custom binding instances for a binding. |
| `SequencerCustomBindingTools.get_custom_binding_type` | `NOUVEAU` | Get the custom binding class for a binding.  Returns the class path of the custom binding type, or an empty st |
| `SequencerCustomBindingTools.get_custom_bindings_of_type` | `NOUVEAU` | Find all bindings of a given custom type in the current sequence. |
| `SequencerImportExportTools.get_linked_anim_sequences` | `NOUVEAU` | Get content paths of all AnimSequences linked to a LevelSequence.  Linked AnimSequences auto-update when the L |
| `SequencerImportExportTools.get_linked_level_sequence` | `NOUVEAU` | Get the content path of the LevelSequence linked to an AnimSequence. |
| `SequencerKeyframingTools.get_channel_names` | `NOUVEAU` | Get the names of all channels on a section.  For example, a 3D Transform section has channels named 'Location. |
| `SequencerKeyframingTools.get_curve_editor_selected_keys` | `NOUVEAU` | Get selected key indices for a channel in the Curve Editor. |
| `SequencerKeyframingTools.get_default_value` | `NOUVEAU` | Get the default value of a float channel. |
| `SequencerKeyframingTools.get_keys` | `NOUVEAU` | Get all keys on a channel, returned as a JSON array.  Each key entry includes its frame number, value, and (fo |
| `SequencerKeyframingTools.get_keys_by_index` | `NOUVEAU` | Get specific keys on a channel by their indices, returned as JSON.  Useful for resolving the keys behind a Cur |
| `SequencerKeyframingTools.get_selected_channels` | `NOUVEAU` | Get the currently selected channels in the Sequencer editor. |
| `SequencerKeyframingTools.get_selected_key_channels` | `NOUVEAU` | Get channels that have selected keys in the Curve Editor. |
| `SequencerOutlinerTools.get_deactivated_nodes` | `NOUVEAU` | Get the currently deactivated outliner nodes. |
| `SequencerOutlinerTools.get_locked_nodes` | `NOUVEAU` | Get the currently locked outliner nodes. |
| `SequencerOutlinerTools.get_muted_nodes` | `NOUVEAU` | Get the currently muted outliner nodes. |
| `SequencerOutlinerTools.get_node_label` | `NOUVEAU` | Get the display label of an outliner node. |
| `SequencerOutlinerTools.get_outliner_children` | `NOUVEAU` | Get child nodes of an outliner node. |
| `SequencerOutlinerTools.get_outliner_paths` | `NOUVEAU` | List the outliner path name of every node in the open sequence.  These paths are the stable way to address nod |
| `SequencerOutlinerTools.get_outliner_selection` | `NOUVEAU` | Get the currently selected nodes in the outliner. |
| `SequencerOutlinerTools.get_outliner_tree` | `NOUVEAU` | Get a full snapshot of the Sequencer outliner tree.  Builds a recursive tree structure from the outliner root  |
| `SequencerOutlinerTools.get_pinned_nodes` | `NOUVEAU` | Get the currently pinned outliner nodes. |
| `SequencerOutlinerTools.get_sections_for_nodes` | `NOUVEAU` | Get sections associated with the given outliner nodes. |
| `SequencerOutlinerTools.get_soloed_nodes` | `NOUVEAU` | Get the currently soloed outliner nodes. |
| `SequencerTools.get_all_binding_tags` | `NOUVEAU` | Get every tag name registered in the sequence.  Uses the MovieSceneBindingTagExtensions C++ library. |
| `SequencerTools.get_binding_id` | `NOUVEAU` | Get the binding ID for a binding proxy.  The binding ID can be used with get_bound_objects to resolve what act |
| `SequencerTools.get_binding_name` | `NOUVEAU` | Get the display name of a binding. |
| `SequencerTools.get_binding_tags` | `NOUVEAU` | Get the tags currently attached to a specific binding. |
| `SequencerTools.get_bindings` | `NOUVEAU` | Get all bindings in the sequence. |
| `SequencerTools.get_bound_objects` | `NOUVEAU` | Get the objects currently resolved by a binding. |
| `SequencerTools.get_child_possessables` | `NOUVEAU` | Get component bindings under an actor binding.  Actor bindings can own child possessable bindings for their co |
| `SequencerTools.get_clock_source` | `NOUVEAU` | Get the clock source for the sequence. |
| `SequencerTools.get_current_sequence` | `NOUVEAU` | Get the root level sequence currently open in the Sequencer editor. |
| `SequencerTools.get_display_rate` | `NOUVEAU` | Get the display frame rate of a sequence. |
| `SequencerTools.get_evaluation_type` | `NOUVEAU` | Get the evaluation type of a sequence. |
| `SequencerTools.get_focused_sequence` | `NOUVEAU` | Get the currently focused level sequence in the hierarchy.  When navigated into a sub-sequence, this returns t |
| `SequencerTools.get_folder_contents` | `NOUVEAU` | Get the tracks and bindings inside a folder. |
| `SequencerTools.get_loop_mode` | `NOUVEAU` | Get the current loop playback mode. |
| `SequencerTools.get_marked_frames` | `NOUVEAU` | Get all marked frames (bookmarks) in the sequence. |
| `SequencerTools.get_playback_range` | `NOUVEAU` | Get the playback start and end frames of a sequence. |
| `SequencerTools.get_playback_speed` | `NOUVEAU` | Get the current playback speed multiplier. |
| `SequencerTools.get_playhead_frame` | `NOUVEAU` | Get the current playhead position in display rate frames. |
| `SequencerTools.get_root_folders` | `NOUVEAU` | Get all root-level folders in the sequence. |
| `SequencerTools.get_section_blend_type` | `NOUVEAU` | Get the blend type of a section. |
| `SequencerTools.get_section_completion_mode` | `NOUVEAU` | Get the completion mode of a section. |
| `SequencerTools.get_section_ease_in` | `NOUVEAU` | Get the effective ease-in duration of a section in frames. |
| `SequencerTools.get_section_ease_out` | `NOUVEAU` | Get the effective ease-out duration of a section in frames. |
| `SequencerTools.get_section_post_roll_frames` | `NOUVEAU` | Get the number of post-roll frames configured on a section. |
| `SequencerTools.get_section_pre_roll_frames` | `NOUVEAU` | Get the number of pre-roll frames configured on a section. |
| `SequencerTools.get_section_properties` | `NOUVEAU` | Get all common properties of a section in a single call.  Useful for testing and verification. Returns range,  |
| `SequencerTools.get_section_range` | `NOUVEAU` | Get the frame range of a section. |
| `SequencerTools.get_section_row_index` | `NOUVEAU` | Get the row index of a section. |
| `SequencerTools.get_section_to_key` | `NOUVEAU` | Get the active section that receives new keys on a track.  When keying properties, Sequencer writes to a speci |
| `SequencerTools.get_sections` | `NOUVEAU` | Get all sections on a track. |
| `SequencerTools.get_selected_bindings` | `NOUVEAU` | Get the currently selected bindings in the Sequencer editor. |
| `SequencerTools.get_selected_folders` | `NOUVEAU` | Get the currently selected folders in the Sequencer editor. |
| `SequencerTools.get_selected_sections` | `NOUVEAU` | Get the currently selected sections in the Sequencer editor. |
| `SequencerTools.get_selected_tracks` | `NOUVEAU` | Get the currently selected tracks in the Sequencer editor. |
| `SequencerTools.get_selection_range` | `NOUVEAU` | Get the selection range (green bar) start and end frames. |
| `SequencerTools.get_sequence_lock_state` | `NOUVEAU` | Check whether the current level sequence is locked. |
| `SequencerTools.get_sub_sequence_hierarchy` | `NOUVEAU` | Get the current sub-sequence hierarchy path.  Returns a list of sub-sections from the root down to the current |
| `SequencerTools.get_tick_resolution` | `NOUVEAU` | Get the internal tick resolution of a sequence. |
| `SequencerTools.get_track_display_name` | `NOUVEAU` | Get the display name of a track. |
| `SequencerTools.get_track_filter_names` | `NOUVEAU` | Get all available track filter names. |
| `SequencerTools.get_tracks_on_binding` | `NOUVEAU` | Get all tracks on a binding. |
| `SequencerTools.get_tracks_on_sequence` | `NOUVEAU` | Get all sequence-level (master) tracks. |
| `SequencerTools.get_view_range` | `NOUVEAU` | Get the visible time range in the Sequencer timeline. |
| `SequencerTools.get_work_range` | `NOUVEAU` | Get the work range of the sequence. |
| `SequencerTools.set_property_name_and_path` | `NOUVEAU` | Configure a property track to animate a specific UProperty.  This binds a generic property track (Float, Bool, |
| `UMGDebugToolSet.GetWidgetLifetimeEvents` | `NOUVEAU` | Renvoyer les événements de durée de vie de widget capturés, du plus récent au plus ancien. |
| `UMGToolSet.GetContainerWidgetNavigationDoc` | `NOUVEAU` | Renvoyer la documentation de navigation/focus pour une classe de widget de conteneur, à la fois les panneaux d |
| `UMGToolSet.GetNamedSlots` | `INCONNU` | Renvoyer les emplacements nommés disponibles et leur contenu, le cas échéant (distincts de la hiérarchie d'arb |
| `UMGToolSet.GetWidgetClassInfo` | `VERIFIE` | Renvoyer la catégorie, la description et l'indicateur de panneau pour une classe de widget unique. Renvoyer un |
| `UMGToolSet.GetWidgets` | `INCONNU` | Renvoyer les informations de blueprint et tous les widgets dans l'ordre d'un parcours en profondeur. Les enfan |
| `UMGToolSet.ListWidgetBlueprints` | `INCONNU` | Répertorier les blueprints de widget dans un dossier de contenu. |
| `UMGToolSet.ListWidgetClasses` | `VERIFIE` | Répertorier les classes de widgets disponibles, filtrées en option par sous-chaîne de nom. |
| `WidgetAnimationToolset.FindWidgetAnimation` | `INCONNU` | Trouver une animation par nom interne. Renvoyer des informations vides (Animation == nullptr) lorsqu'il n'est  |
| `WidgetAnimationToolset.GetWidgetAnimationBindings` | `INCONNU` | Obtenir toutes les liaisons sur une animation de widget en tant qu'entrées FMovieSceneBindingProxy |
| `WidgetAnimationToolset.ListWidgetAnimations` | `INCONNU` | Lister toutes les animations sur un blueprint de widget |
| `WidgetStaticAnalysisToolset.GetViewModelConnectionMap` | `NOUVEAU` | Rechercher inversement chaque blueprint de widget dont la vue MVVM fait référence à ViewModelClass, et renvoye |
| `WidgetStaticAnalysisToolset.GetWidgetConnectionMap` | `NOUVEAU` | Mapper chaque connexion sur WidgetBlueprint (liaisons de champs MVVM, liaisons d'événements, délégués et liais |
| `WidgetStaticAnalysisToolset.GetWidgetTreeDepth` | `NOUVEAU` | Renvoyer la profondeur maximale de l’arborescence de widgets. Profondeur : racine sans enfants = 0 ; racine +  |
| `WidgetStaticAnalysisToolset.TraceWidgetPropertyOverrides` | `NOUVEAU` | Tracer chaque écriture détectable statiquement vers une propriété de widget à travers toute l'arborescence, en |

## Phase 3/4 · Pose géométrie, Primitives & Transforms (Graybox) (`03_pose_geometrie_graybox` — 53 outils)
*Responsable : Outbox / Scripts pose*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorToolset.AddTag` | `NOUVEAU` | Ajouter une balise à un acteur. |
| `ActorToolset.SetActorTransform` | `NOUVEAU` | Mettre à jour la position, la rotation et/ou l'échelle d'un acteur. Conserver la valeur actuelle de tout param |
| `ActorToolset.SetLabel` | `NOUVEAU` | Définir le nom lisible de l'acteur. |
| `GeometryTools.append_box` | `NOUVEAU` | Appends a box of the given dimensions to the component's mesh. |
| `GeometryTools.append_cone` | `NOUVEAU` | Appends a cone (or truncated cone) to the component's mesh. |
| `GeometryTools.append_cylinder` | `NOUVEAU` | Appends a cylinder of the given radius and height to the component's mesh. |
| `GeometryTools.append_disc` | `NOUVEAU` | Appends a flat disc to the component's mesh. |
| `GeometryTools.append_sphere` | `NOUVEAU` | Appends a sphere of the given radius to the component's mesh. |
| `GeometryTools.append_torus` | `NOUVEAU` | Appends a torus to the component's mesh. |
| `LevelToolset.AddToSceneFromClass` | `NOUVEAU` | Créer une instance de la classe Actor spécifiée avec la transformation spécifiée. |
| `LevelToolset.ReplaceActorsWithClass` | `NOUVEAU` | Remplacer les acteurs dans la scène par de nouvelles instances d'une classe d'acteur native, correspondant à l |
| `LevelToolset.SetActorFolder` | `NOUVEAU` | Attribuer un acteur au dossier spécifié dans l'organiseur.  Crée automatiquement le dossier s'il n'existe pas. |
| `LevelToolset.SetActorHidden` | `NOUVEAU` | Afficher ou masquer l'acteur dans le hublot de l'éditeur et dans l'organiseur.  Il s'agit de la même visibilit |
| `PCGSpatialToolset.RunPCGInstantGraph` | `NOUVEAU` | Exécute un graphique PCG instantané avec les paramètres spécifiés en mode feu et oubli (Doit être appelé direc |
| `PCGToolset.AddCommentBox` | `NOUVEAU` | Ajouter une zone de commentaire autour des nœuds donnés  Remarque : si la boîte englobante des nœuds inclut d' |
| `PCGToolset.AddNode` | `NOUVEAU` | Ajouter un nœud natif au graphique. |
| `PCGToolset.AddSubgraphNode` | `NOUVEAU` | Ajouter un nœud de sous-graphique au graphique. |
| `PCGToolset.ConnectNodePins` | `NOUVEAU` | Ajouter une arête entre deux nœuds connectés aux broches spécifiées. |
| `PCGToolset.CreateGraph` | `NOUVEAU` | Créer une nouvelle ressource de graphique PCG enregistrée. |
| `PCGToolset.DisconnectNodePins` | `NOUVEAU` | Supprimer l'arête entre deux nœuds connectés aux broches spécifiées. |
| `PCGToolset.DrawSpline` | `NOUVEAU` | Incite l'utilisateur à dessiner une spline dans le hublot pour l'utiliser plus tard dans la construction du mo |
| `PCGToolset.ExecuteGraphInstance` | `NOUVEAU` | Exécute l'instance de graphique et renvoie tous les problèmes rencontrés pendant l'exécution. |
| `PCGToolset.GetGraphDescription` | `NOUVEAU` | Renvoie la description d'un graphique PCG. |
| `PCGToolset.GetGraphInstanceParams` | `NOUVEAU` | Obtenir les paramètres d'instance de graphique d'un acteur spécifique, l'acteur DOIT avoir une instance de gra |
| `PCGToolset.GetGraphSchema` | `NOUVEAU` | Renvoie le schéma pour les paramètres de graphique d'un graphique PCG |
| `PCGToolset.GetGraphStructure` | `NOUVEAU` | Renvoyer la structure complète d'un graphique PCG, y compris tous les nœuds, les connexions, les paramètres ex |
| `PCGToolset.GetNativeNodeSchema` | `NOUVEAU` | Renvoyer le schéma pour un type de nœud PCG, y compris les broches d'entrée/sortie, les paramètres et leurs ty |
| `PCGToolset.GetNodeDataView` | `NOUVEAU` | Renvoie une vue des données JSON des données de sortie d'un nœud spécifique de la dernière exécution du graphi |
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
| `PrefabToolset.ApplyPrefabEdits` | `NOUVEAU` | Recompile a prefab so that edits to its contents reach its already-placed instances. Not undoable, and does no |
| `PrefabToolset.BreakPrefabInstance` | `NOUVEAU` | Detach a placed prefab instance from its prefab, leaving a plain entity with the same contents. Later edits to |
| `PrefabToolset.CreatePrefab` | `NOUVEAU` | Create an empty Verse prefab asset. |
| `PrefabToolset.CreatePrefabFromEntities` | `NOUVEAU` | Create a Verse prefab asset out of entities already placed in the scene. The entities move into the prefab and |
| `PrefabToolset.GetPrefab` | `NOUVEAU` | Read a prefab asset's handles, to edit its contents or place an instance of it. |
| `PrefabToolset.GetPrefabForEntity` | `NOUVEAU` | Find the prefab an entity comes from. The entity can be a placed instance, an entity inherited from one, or pa |
| `PrefabToolset.GetPrefabOverrides` | `NOUVEAU` | List a placed prefab instance's local changes: what differs between it and its prefab. A change recorded on an |
| `PrefabToolset.ResetPrefabInstance` | `NOUVEAU` | Discard a placed prefab instance's local changes, restoring it to the prefab's own layout. Entities and compon |
| `PrimitiveToolset.AddCone` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cône à un acteur. |
| `PrimitiveToolset.AddCube` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cube à un acteur. |
| `PrimitiveToolset.AddCylinder` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de cylindre à un acteur. |
| `PrimitiveToolset.AddSphere` | `NOUVEAU` | Ajouter un StaticMeshComponent en forme de sphère à un acteur. |

## Phase 5 · Catalogue Fortnite/Fab, Pose d'assets & Import 3D/Textures (`04_assets_catalogue_import` — 86 outils)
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
| `CurveTableToolset.AddKey` | `NOUVEAU` | Ajouter une clé à une ligne. |
| `CurveTableToolset.AddRow` | `NOUVEAU` | Ajouter une ligne à la table de courbes avec une valeur par défaut facultative. |
| `CurveTableToolset.Create` | `NOUVEAU` | Créer une ressource CurveTable. |
| `CurveTableToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources CurveTable |
| `CurveTableToolset.GetKeys` | `NOUVEAU` | Renvoyer toutes les clés d'une ligne. |
| `CurveTableToolset.ImportFile` | `NOUVEAU` | Importer un fichier depuis le disque en tant que ressource CurveTable La première colonne du fichier correspon |
| `CurveTableToolset.ListRows` | `NOUVEAU` | Répertorier les noms de toutes les lignes de la table de courbes. |
| `CurveTableToolset.SetKeys` | `NOUVEAU` | Remplacer toutes les clés d'une ligne par la liste fournie. |
| `DataTableToolset.AddRows` | `NOUVEAU` | Ajouter de nouvelles lignes avec des valeurs par défaut à la table de données. |
| `DataTableToolset.Create` | `NOUVEAU` | Créer une ressource DataTable avec le schéma de colonnes spécifié. |
| `DataTableToolset.Diff` | `NOUVEAU` | Renvoyer une différence textuelle lisible entre deux ressources DataTable. |
| `DataTableToolset.GetRows` | `NOUVEAU` | Renvoyer les valeurs des colonnes d'une ou plusieurs lignes sous forme de chaîne JSON. |
| `DataTableToolset.GetSchema` | `NOUVEAU` | Renvoyer le schéma de colonnes de la table de données sous forme de chaîne JSON. |
| `DataTableToolset.ImportFile` | `NOUVEAU` | Importer un fichier depuis le disque en tant que ressource DataTable. Les colonnes du fichier doivent correspo |
| `DataTableToolset.ListRows` | `NOUVEAU` | Répertorier les noms de toutes les lignes de la table de données |
| `DataTableToolset.SearchRowStructs` | `NOUVEAU` | Rechercher les structures qui peuvent être utilisées comme schéma DataTable. |
| `DataTableToolset.SetRows` | `NOUVEAU` | Définir les valeurs des colonnes d'une ou plusieurs lignes. |
| `FabLibraryToolset.GetFabListingDetails` | `NOUVEAU` | Reads the full details of one Fab listing: description, tags, licences and their prices, rating.  Use this aft |
| `FabLibraryToolset.InstallFabListing` | `NOUVEAU` | Adds something the user owns on Fab, or a free listing, to the open project - UEFN content, a UEFN source proj |
| `FabLibraryToolset.SearchFabListings` | `NOUVEAU` | Searches the whole Fab marketplace, as JSON: { query, results: [...], nextCursor }.  Use this when the user wa |
| `FabLibraryToolset.SearchFabMyLibrary` | `NOUVEAU` | Lists or searches the user's Fab library - everything they have license to on Fab, across every asset format - |
| `LevelToolset.AddToSceneFromAsset` | `NOUVEAU` | Créer un acteur dans la scène à partir d'une ressource |
| `LevelToolset.ReplaceActorsWithAsset` | `NOUVEAU` | Remplacer les acteurs dans la scène par de nouveaux acteurs créés à partir d'une ressource (par exemple, un ma |
| `PhysicsAssetToolset.GetBodyMassScale` | `INCONNU` | Renvoyer le multiplicateur d'échelle de masse du corps donné. |
| `PhysicsAssetToolset.GetBodyNames` | `VERIFIE` | Renvoyer le nom de l'os pour chaque corps rigide dans une ressource physique. |
| `PhysicsAssetToolset.GetBodyPhysicsMode` | `INCONNU` | Renvoyer le mode de simulation physique pour le corps donné. |
| `PhysicsAssetToolset.GetBodyShapes` | `INCONNU` | Renvoyer toutes les formes de collision attribuées à un corps. |
| `PhysicsAssetToolset.GetConstraints` | `VERIFIE` | Renvoyer toutes les contraintes de la ressource physique avec leurs limites angulaires actuelles. |
| `PlaysetEditorSubsystem.GeneratePlayset` | `NOUVEAU` | Save the playset level open in the editor and regenerate the playset built from it, creating the playset if th |
| `PlaysetEditorSubsystem.GetPlaysetActorCounts` | `NOUVEAU` | How many actors of each class a playset places, counted from its level when it was last generated. Use it afte |
| `PlaysetEditorSubsystem.GetPlaysetFingerprint` | `NOUVEAU` | A fingerprint of everything a playset places, as baked by its last generation: each actor's class, baked prope |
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
| `SkeletalMeshToolset.ImportFile` | `NOUVEAU` | Importer un fichier de maillage depuis le disque en tant que ressource SkeletalMesh.  Le fichier source doit c |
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
| `StaticMeshToolset.ImportFile` | `NOUVEAU` | Importer un fichier de maillage depuis le disque en tant que ressource StaticMesh.  Prend en charge les format |
| `StaticMeshToolset.IsNaniteMesh` | `NOUVEAU` | Indiquer s'il s'agit d'un maillage Nanite.  Cette valeur reflète l'état actuel du maillage, elle peut donc pré |
| `StaticMeshToolset.SetCollisionComplexity` | `NOUVEAU` | Définir le comportement de traçage de collision d'un maillage statique. |
| `StaticMeshToolset.SetLodThresholds` | `NOUVEAU` | Définir les seuils de taille à l'écran auxquels chaque LOD devient actif.  Les seuils doivent être dans un ord |
| `StaticMeshToolset.SetNaniteEnabled` | `NOUVEAU` | Activer ou désactiver Nanite pour un maillage statique.  La modification de ce paramètre déclenche une nouvell |
| `StaticMeshToolset.SetQualityLevelMinLod` | `NOUVEAU` | Fusionner les remplacements de LOD min. par niveau de qualité dans un maillage statique.  Les niveaux de quali |
| `StaticMeshToolset.SetQualityLevelMinLodDefault` | `NOUVEAU` | Définir le LOD min. de repli pour les niveaux de qualité sans remplacement explicite.  Les remplacements exist |

## Phase 2A/3/5 · Appareils UEFN (Devices) & Câblage Gameplay (`05_devices_gameplay` — 35 outils)
*Responsable : Game Designer / Outbox*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `DeviceToolset.AddEventBinding` | `VERIFIE` | Bind a source device's event to a target device's function so the event triggers it (idempotent -- re-binding  |
| `DeviceToolset.GetBindingOptions` | `VERIFIE` | Get the source events and target functions a device exposes for binding. |
| `DeviceToolset.GetClassicDeviceOptionValues` | `NOUVEAU` | List the values one user option of a placed classic device accepts, for an option whose values ListClassicDevi |
| `DeviceToolset.GetDeviceProperties` | `INCONNU` | Read named settings from a Verse creative_device. |
| `DeviceToolset.ListClassicDeviceOptions` | `NOUVEAU` | List a placed classic (Blueprint) device's user options (the settings its Details panel exposes) with the valu |
| `DeviceToolset.ListDeviceAssets` | `VERIFIE` | List the project's placeable Creative devices -- classic (Blueprint) and Verse (creative_device). |
| `DeviceToolset.ListDeviceProperties` | `INCONNU` | List a Verse creative_device's editable settings as a JSON property schema, with friendly names. |
| `DeviceToolset.ListEventBindings` | `VERIFIE` | List the event bindings currently wired into a device's target functions. |
| `DeviceToolset.PlaceDevice` | `VERIFIE` | Place a catalog device (classic or Verse) into the level. Providing an item definition places a spawner for th |
| `DeviceToolset.SetClassicDeviceOption` | `NOUVEAU` | Set one user option on a placed classic device, rejecting any value the option does not accept and any option  |
| `DeviceToolset.SetDeviceProperty` | `INCONNU` | Set one editable setting on a Verse creative_device. |
| `FortPlayerToolset.GetLocalPlayerState` | `NOUVEAU` | Snapshots the local player's pawn transform, velocity and control rotation |
| `GameplayTagsToolset.FindReferencersByTag` | `INCONNU` | Renvoyer les ressources qui font référence à une balise de jeu. |
| `GameplayTagsToolset.GetTagInfo` | `VERIFIE` | Renvoyer des informations détaillées sur une balise de jeu en particulier. |
| `GameplayTagsToolset.ListTags` | `VERIFIE` | Renvoyer les balises de jeu enregistrées dans le projet. |
| `GameplayTagsToolset.ListTagsInSource` | `VERIFIE` | Renvoyer toutes les balises de jeu définies dans une source de balises spécifique. |
| `QuestEditorToolset.AskUser` | `NOUVEAU` | Ask User |
| `QuestEditorToolset.ClearFindings` | `NOUVEAU` | Clear Findings |
| `QuestEditorToolset.DescribeProperty` | `NOUVEAU` | Describe Property |
| `QuestEditorToolset.EditQuest` | `NOUVEAU` | Edit Quest |
| `QuestEditorToolset.FindLocationTags` | `NOUVEAU` | Find Location Tags |
| `QuestEditorToolset.FindSimilarQuests` | `NOUVEAU` | Find Similar Quests |
| `QuestEditorToolset.FindTags` | `NOUVEAU` | Find Tags |
| `QuestEditorToolset.FindTagsMatching` | `NOUVEAU` | Find Tags Matching |
| `QuestEditorToolset.GetOpenQuest` | `NOUVEAU` | Get Open Quest |
| `QuestEditorToolset.GetQuestContext` | `NOUVEAU` | Get Quest Context |
| `QuestEditorToolset.GetQuestStructure` | `NOUVEAU` | Get Quest Structure |
| `QuestEditorToolset.HighlightProperty` | `NOUVEAU` | Highlight Property |
| `QuestEditorToolset.ListEditableProperties` | `NOUVEAU` | List Editable Properties |
| `QuestEditorToolset.ListGateTypes` | `NOUVEAU` | List Gate Types |
| `QuestEditorToolset.ListObjectiveVerbs` | `NOUVEAU` | List Objective Verbs |
| `QuestEditorToolset.ListQuestSkills` | `NOUVEAU` | List Quest Skills |
| `QuestEditorToolset.PrepareQuest` | `NOUVEAU` | Prepare Quest |
| `QuestEditorToolset.RunHealth` | `NOUVEAU` | Run Health |
| `QuestEditorToolset.ShowFindings` | `NOUVEAU` | Show Findings |

## Phase 2A/3/5/7 · Code Verse, Compilation & Editables (`06_verse_code_build` — 8 outils)
*Responsable : Programmeur Verse / Scripts*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `SessionToolset.GetVerseOutput` | `NOUVEAU` | Read the Verse output of the play-in-client session, as reported by the server (local or remote): Print() outp |
| `VerseFieldsToolset.GetSupportedVerseFieldTypes` | `INCONNU` | Accepted Spec.Type / Spec.EventParameterTypes values. Query this instead of assuming a fixed list -- it reads  |
| `VerseFieldsToolset.ListVerseFields` | `INCONNU` | Lists the Verse-authored fields on a Widget Blueprint. |
| `VerseToolset.BuildAll` | `VERIFIE` | Compile all Verse code in the project. |
| `VerseToolset.FileTree` | `NOUVEAU` | Render a directory's .verse files as a compact tree. Other files, and subdirectories with no .verse file anywh |
| `VerseToolset.Grep` | `VERIFIE` | Search .verse files for a pattern. |
| `VerseToolset.ListFiles` | `VERIFIE` | List a directory's .verse files and subdirectories (other files are omitted). |
| `VerseToolset.ReadFile` | `VERIFIE` | Read a .verse file. |

## Phase 6/7 · Matériaux, Lumière, Caméra & Captures visuelles (`07_materiaux_lumiere_captures` — 122 outils)
*Responsable : DA / Critique / Finitions*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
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
| `EditorAppToolset.CaptureAssetImage` | `VERIFIE` | Renders a thumbnail for the specified asset (e.g. static meshes, skeletal meshes, skeletons, animations, monta |
| `EditorAppToolset.CaptureEditorImage` | `VERIFIE` | Capturer une image de toute l'application de l'éditeur telle que l'utilisateur la voit. |
| `EditorAppToolset.CaptureViewport` | `VERIFIE` | Capturer le hublot de niveau avec des annotations facultatives.  Le rendu des annotations superpose une grille |
| `EditorAppToolset.GetCameraTransform` | `VERIFIE` | Renvoyer la position et la rotation de la caméra du hublot de niveau. |
| `EditorAppToolset.SetCameraTransform` | `VERIFIE` | Définir la position et/ou la rotation de la caméra du hublot du niveau. Conserver la valeur actuelle de tout p |
| `EditorAppToolset.SetViewportViewMode` | `VERIFIE` | Définir le mode d’affichage du hublot actif de l’éditeur de niveau (par ex. Éclairé, non éclairé, fils de fer, |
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
| `SceneCaptureToolset.Capture` | `NOUVEAU` | Rendu hors écran à partir du monde et de la caméra donnés en utilisant le mode spécifié. Utiliser ListModes po |
| `SceneCaptureToolset.CaptureActiveEditorView` | `NOUVEAU` | Capturer la caméra de l'éditeur active hors écran en utilisant le mode demandé, sans modifier le hublot. Les a |
| `SceneCaptureToolset.CaptureGameViewport` | `NOUVEAU` | Lire le tampon d’image du hublot de jeu ou de PIE actuel sans nouveau rendu. Capturer l’état actuel du hublot. |
| `SceneCaptureToolset.DescribeMode` | `NOUVEAU` | Décrire l'objectif, l'interprétation, les limites, les sous-modes enregistrés et la valeur par défaut d'un mod |
| `SceneCaptureToolset.GetActiveEditorView` | `NOUVEAU` | Prendre un instantané du monde, de la caméra et des plans de détourage du hublot de niveau de l'éditeur actif. |
| `SceneCaptureToolset.ListModes` | `NOUVEAU` | Répertorier les noms de mode canoniques, y compris les modes actuellement non disponibles. Les alias ne sont p |
| `SceneCaptureToolset.ListViews` | `NOUVEAU` | Capturer des acteurs avec des composants de caméra actifs et des gestionnaires de caméra de joueur dans le mon |
| `SceneCaptureToolset.ListWorlds` | `NOUVEAU` | Répertorier les mondes de l'éditeur, du PIE et du jeu dans les contextes de monde du moteur, y compris les mon |
| `SequencerTools.create_camera` | `NOUVEAU` | Create a new cine camera actor in the sequence. |
| `SequencerTools.is_camera_cut_locked` | `NOUVEAU` | Check if the camera cut is locked to the viewport. |
| `SequencerTools.set_camera_cut_binding` | `NOUVEAU` | Set which camera a camera cut section uses. |
| `SequencerTools.set_camera_lock` | `NOUVEAU` | Lock or unlock the camera cut to the viewport. |
| `SkeletalMeshToolset.GetMaterial` | `NOUVEAU` | Renvoyer le matériau attribué à un créneau nommé d'un maillage squelettique. |
| `SkeletalMeshToolset.GetMaterialSlots` | `NOUVEAU` | Renvoyer les noms de tous les créneaux de matériau d'un maillage squelettique.  Les noms de créneaux de matéri |
| `SkeletalMeshToolset.SetMaterial` | `NOUVEAU` | Assigner un matériau à un créneau nommé d'une ressource de maillage squelettique.  Cela affecte toutes les ins |
| `SoundWaveToolset.ImportFile` | `NOUVEAU` | Importer un fichier audio à partir du disque en tant que ressource d'onde sonore.  Accepte les extensions décl |
| `StaticMeshToolset.GetMaterial` | `NOUVEAU` | Renvoyer le matériau assigné à un créneau nommé d'un maillage statique. |
| `StaticMeshToolset.GetMaterialSlots` | `NOUVEAU` | Renvoyer les noms de tous les créneaux de matériau d'un maillage statique.  Les noms de créneaux de matériaux  |
| `StaticMeshToolset.SetMaterial` | `NOUVEAU` | Assigner un matériau à un créneau nommé d'une ressource de maillage statique.  Cela affecte toutes les instanc |
| `TextureToolset.ExportPng` | `NOUVEAU` | Exporter une texture vers un fichier PNG sur le disque. |
| `TextureToolset.GetSize` | `NOUVEAU` | Renvoyer les dimensions d'une Texture2D en pixels. |
| `TextureToolset.ImportFile` | `NOUVEAU` | Importer un fichier image depuis le disque en tant que ressource Texture2D. |
| `TextureToolset.ReadTexture` | `NOUVEAU` | Lire une Texture et la renvoyer sous forme d'image. |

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

## Phase 8 · Mémoire, Streaming, HLOD & Terrain (Landscape) (`09_memoire_perf_terrain` — 28 outils)
*Responsable : Optimisation / Audit*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `EditorAppToolset.ListEditorModes` | `VERIFIE` | Répertorier les identifiants de tous les modes d’éditeur enregistrés (par ex. "EM_Default", "EM_Landscape", "E |
| `InsightsTargetToolset.ListCaptures` | `NOUVEAU` | The captures taken through these tools in this editor session. Other trace files in the profiling directory ar |
| `InsightsTargetToolset.ListSavedCaptures` | `NOUVEAU` | The trace files in the profiling directory, including the captures these tools took in earlier editor sessions |
| `InsightsTargetToolset.ListTargets` | `NOUVEAU` | Lists the client and server processes of the running session. The other profiling toolsets take an InstanceId  |
| `MaterialCostToolset.GetCost` | `NOUVEAU` | Get Cost |
| `MaterialCostToolset.GetGraph` | `NOUVEAU` | Get Graph |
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
| `TimingProfilerToolset.CanCapture` | `NOUVEAU` | Whether a trace can be captured from this target. A server also needs secure tracing support on both ends; one |
| `TimingProfilerToolset.GetCaptureStatus` | `NOUVEAU` | Current recording state of the target. |
| `TimingProfilerToolset.GetRecordedChannels` | `NOUVEAU` | The trace channels StartCapture enables for a kind of target.  csv: CPU scopes on the game and render threads  |
| `TimingProfilerToolset.StartCapture` | `NOUVEAU` | Starts recording a trace from the target to a .utrace file. It runs until StopCapture, so the user reproduces  |
| `TimingProfilerToolset.StopCapture` | `NOUVEAU` | Stops the capture and waits for the file to be written.  The file's timeline starts at process launch, not at  |

## BLOQUÉ · Outils dangereux / destructifs / interdits (`10_dangereux_ou_interdits` — 126 outils)
*Responsable : Coupe-circuit (ne jamais appeler sans humain)*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `ActorToolset.RemoveComponent` | `NOUVEAU` | Supprimer un composant d'une instance d'acteur ou d'un blueprint. |
| `ActorToolset.RemoveTag` | `NOUVEAU` | Supprimer une balise d'un acteur |
| `AssetToolset.CreateFolder` | `NOUVEAU` | Créer un dossier au chemin spécifié. |
| `AssetToolset.Delete` | `NOUVEAU` | Supprimer une ressource ou un dossier. |
| `AssetToolset.Duplicate` | `NOUVEAU` | Créer une copie d'un dossier ou d'une ressource. |
| `AssetToolset.Move` | `NOUVEAU` | Déplacer ou renommer une ressource ou un dossier. |
| `AssetToolset.RemoveUserAssetTags` | `NOUVEAU` | Supprimer les balises de ressource utilisateur spécifiées d'une ressource  Transmettre les noms des balises sa |
| `CurveAtlasToolset.RemoveGradient` | `NOUVEAU` | Supprimer un dégradé d'un atlas, en décalant les lignes suivantes vers le haut pour combler le vide. |
| `CurveTableToolset.RemoveRow` | `NOUVEAU` | Supprimer une ligne de la table de courbes. |
| `CurveTableToolset.RenameRow` | `NOUVEAU` | Renommer une ligne dans la table de courbes. |
| `DataTableToolset.RemoveRows` | `NOUVEAU` | Supprimer des lignes de la table de données. |
| `DataTableToolset.RenameRows` | `NOUVEAU` | Renommer une ou plusieurs lignes dans la table de données. |
| `DeviceToolset.RemoveEventBinding` | `VERIFIE` | Remove an event binding from a source device's event to a target device's function. |
| `EditorAppToolset.DestroyCollection` | `VERIFIE` | Supprimer la collection spécifiée. |
| `EditorAppToolset.RemoveAssetsFromCollection` | `VERIFIE` | Supprimer les ressources de la collection spécifiée. |
| `EntityToolset.DeleteEntity` | `INCONNU` | Delete a Verse entity from the current editor scene. Also destroys its child entities and components. |
| `EntityToolset.RemoveComponent` | `VERIFIE` | Remove a component from a Verse entity. |
| `EntityToolset.RenameEntity` | `NOUVEAU` | Rename a Verse entity, changing the label the outliner shows. |
| `LevelToolset.DeleteFolder` | `NOUVEAU` | Supprimer un dossier de l'organiseur.  Les acteurs directement présents dans le dossier sont déplacés vers le  |
| `LevelToolset.RemoveActorsFromDataLayer` | `NOUVEAU` | Supprimer des acteurs d'une couche de données. Les acteurs qui ne sont pas dans la couche restent inchangés. |
| `LevelToolset.RenameFolder` | `NOUVEAU` | Renommer un dossier dans l'organiseur.  Mettre à jour le chemin du dossier pour tous les acteurs du dossier et |
| `MVVMToolset.AddViewModelProperty` | `DANGEREUX_UNTESTE` | Ajouter une propriété à un ViewModel existant. Le ViewModel est compilé automatiquement lorsqu’il est ajouté e |
| `MVVMToolset.AddViewModelToWidget` | `DANGEREUX_UNTESTE` | Ajouter un ViewModel au WidgetBlueprint |
| `MVVMToolset.CreateViewBinding` | `DANGEREUX_UNTESTE` | Créer une liaison d'affichage entre SourceProperty et la propriété de destination. Si le paramètre ConversionN |
| `MVVMToolset.CreateViewEventBinding` | `DANGEREUX_UNTESTE` | Créer une liaison d’événements de vue entre EventProperty et la propriété de destination. |
| `MVVMToolset.FixupMVVMData` | `DANGEREUX_UNTESTE` | Tenter de réparer les données MVVM. Cette fonction peut être appelée si les graphiques de blueprint générés pa |
| `MVVMToolset.RemoveViewCondition` | `NOUVEAU` | Supprimer une condition de la vue du blueprint de widget. Ce paramètre n'est pas pris en charge pendant l'exéc |
| `MVVMToolset.RemoveWidgetViewBinding` | `DANGEREUX_UNTESTE` | Supprimer la liaison de vue sur le WidgetBlueprint |
| `MVVMToolset.SetBindingMode` | `DANGEREUX_UNTESTE` | Définir le mode de liaison (OneTimeToDestination/OneWayToDestination/TwoWay/OneWayToSource) d'une liaison de v |
| `MVVMToolset.SetWidgetViewConfig` | `DANGEREUX_UNTESTE` | Écrire la configuration de la vue MVVM sur la vue du WidgetBlueprint. |
| `MaterialToolset.DeleteExpression` | `NOUVEAU` | Supprimer un nœud d'expression d'un graphique de matériau ou MaterialFunction. |
| `MaterialToolset.DeleteParameterGroup` | `NOUVEAU` | Supprimer un groupe de paramètres et retirer du groupe tous les paramètres qui lui appartiennent.  Les express |
| `MaterialToolset.DeleteUnusedExpressions` | `NOUVEAU` | Supprimer tous les nœuds d'expression qui ne sont connectés à aucune sortie du matériau.  Utile pour nettoyer  |
| `MaterialToolset.RenameParameterGroup` | `NOUVEAU` | Renommer un groupe de paramètres dans toutes les expressions de paramètres d'un matériau ou d'une MaterialFunc |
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
| `SequencerControlRigTools.delete_anim_layer` | `NOUVEAU` | Delete an animation layer at the specified index. |
| `SequencerControlRigTools.delete_space` | `NOUVEAU` | Delete a space-switch key at a specific frame.  Performs compensation to the new space automatically. |
| `SequencerControlRigTools.duplicate_anim_layer` | `NOUVEAU` | Duplicate an animation layer at the specified index. |
| `SequencerControlRigTools.move_space` | `NOUVEAU` | Move a space-switch key from one frame to another. |
| `SequencerKeyframingTools.remove_key_at_frame` | `NOUVEAU` | Remove a key at a specific frame from a channel. |
| `SequencerTools.delete_all_marked_frames` | `NOUVEAU` | Delete all marked frames from the sequence. |
| `SequencerTools.delete_marked_frame` | `NOUVEAU` | Delete a marked frame by index. |
| `SequencerTools.remove_actors_from_binding` | `NOUVEAU` | Remove specific actors from a binding. |
| `SequencerTools.remove_all_bindings` | `NOUVEAU` | Remove all bound actors from a binding. |
| `SequencerTools.remove_binding` | `NOUVEAU` | Remove a binding from the sequence. |
| `SequencerTools.remove_binding_tag` | `NOUVEAU` | Remove a tag from the sequence entirely.  Clears the tag from every binding that had it and unregisters the ta |
| `SequencerTools.remove_invalid_bindings` | `NOUVEAU` | Remove missing or broken actor references from a binding. |
| `SequencerTools.remove_root_folder` | `NOUVEAU` | Remove a root-level folder from the sequence. |
| `SequencerTools.remove_section` | `NOUVEAU` | Remove a section from its track. |
| `SequencerTools.remove_track` | `NOUVEAU` | Remove a track from a binding. |
| `SequencerTools.remove_track_from_sequence` | `NOUVEAU` | Remove a sequence-level (master) track. |
| `SessionToolset.PushChanges` | `DANGEREUX_UNTESTE` | Re-send modified project data to the connected server. |
| `SessionToolset.StartGame` | `DANGEREUX_UNTESTE` | Start the in-game match on the connected server. |
| `SessionToolset.StartSession` | `DANGEREUX_UNTESTE` | Upload the open project and launch a play-in-client session. |
| `SessionToolset.StopGame` | `DANGEREUX_UNTESTE` | Stop the running in-game match on the connected server. |
| `SessionToolset.StopSession` | `DANGEREUX_UNTESTE` | Disconnect from and tear down the active play-in-client session. |
| `SkeletalMeshToolset.RemoveSocket` | `NOUVEAU` | Supprimer un connecteur nommé d'un maillage squelettique. |
| `SkeletalMeshToolset.RenameSocket` | `NOUVEAU` | Renommer un connecteur d'un maillage squelettique. |
| `StaticMeshToolset.RemoveCollisions` | `NOUVEAU` | Supprimer toutes les formes de collision d'un maillage statique. |
| `StaticMeshToolset.RemoveLods` | `NOUVEAU` | Supprimer tous les LOD générés automatiquement d'un maillage statique, en conservant uniquement le LOD0. |
| `UMGToolSet.AddUIComponent` | `DANGEREUX_UNTESTE` | Ajouter un composant d’interface utilisateur de la classe donnée au widget nommé. |
| `UMGToolSet.AddWidget` | `DANGEREUX_UNTESTE` | Ajouter un widget à l’arborescence à la position spécifiée. Lorsque ParentWidget est nul et qu’aucune racine n |
| `UMGToolSet.CompileWidgetBlueprint` | `DANGEREUX_UNTESTE` | Compiler un blueprint de widget. Renvoyer false avec les détails de l’erreur si la compilation échoue. Les err |
| `UMGToolSet.CreateWidgetBlueprint` | `DANGEREUX_UNTESTE` | Créer une nouvelle ressource de blueprint de widget. Renvoyer le blueprint ou nullptr en cas d’échec. |
| `UMGToolSet.MoveUIComponent` | `DANGEREUX_UNTESTE` | Déplacer un composant d’interface utilisateur avant ou après un autre composant sur le même widget. |
| `UMGToolSet.MoveWidget` | `DANGEREUX_UNTESTE` | Déplacer un widget vers un nouveau panneau parent à la position spécifiée. Renvoyer les informations de widget |
| `UMGToolSet.RemoveUIComponent` | `DANGEREUX_UNTESTE` | Supprimer un composant d’interface utilisateur de la classe donnée du widget nommé. |
| `UMGToolSet.RemoveWidget` | `DANGEREUX_UNTESTE` | Supprimer un widget et ses enfants de l’arborescence. |
| `UMGToolSet.RenameWidget` | `DANGEREUX_UNTESTE` | Renommer un widget. Renvoyer les informations de widget mises à jour ou vide en cas d’échec. |
| `UMGToolSet.ReplaceWidgetWithChild` | `DANGEREUX_UNTESTE` | Remplacer un widget de panneau par son premier enfant, en supprimant le panneau de l’arborescence. Le widget à |
| `UMGToolSet.ReplaceWidgetWithNamedSlot` | `DANGEREUX_UNTESTE` | Remplacer un widget hôte par le contenu de l’un de ses créneaux nommés. L’hôte doit implémenter INamedSlotInte |
| `UMGToolSet.ReplaceWidgetWithTemplate` | `DANGEREUX_UNTESTE` | Remplacer une instance de widget dans l’arborescence des widgets du blueprint par une nouvelle instance créée  |
| `UMGToolSet.SetNamedSlotContent` | `DANGEREUX_UNTESTE` | Déplacer ou ajouter du contenu pour un emplacement nommé. Utiliser ceci pour définir un nouveau widget basé su |
| `UMGToolSet.WrapWidgets` | `DANGEREUX_UNTESTE` | Encapsuler un ou plusieurs widgets dans un nouveau widget de panneau de la classe spécifiée. Seuls les widgets |
| `VerseFieldsToolset.AddVerseField` | `DANGEREUX_UNTESTE` | Adds a new Verse field (variable) to a Widget Blueprint. The field becomes bindable (FieldNotify) and is refle |
| `VerseFieldsToolset.BindWidgetPropertyToVerseField` | `DANGEREUX_UNTESTE` | Binds a widget property to a Verse field on the same Widget Blueprint (the field is the MVVM SelfContext sourc |
| `VerseFieldsToolset.DuplicateVerseField` | `DANGEREUX_UNTESTE` | Duplicates a Verse field under a new name. Recompiles. Not supported during PIE. |
| `VerseFieldsToolset.EditVerseField` | `DANGEREUX_UNTESTE` | Edits an existing Verse field (retype/default/access/mutability). Recompiles. Not supported during PIE. |
| `VerseFieldsToolset.RemoveVerseField` | `DANGEREUX_UNTESTE` | Removes a Verse field by name. Recompiles. Not supported during PIE. |
| `VerseToolset.Copy` | `DANGEREUX_UNTESTE` | Copy a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseToolset.CreateDirectory` | `DANGEREUX_UNTESTE` | Create a directory, including any missing parent directories. |
| `VerseToolset.Delete` | `DANGEREUX_UNTESTE` | Delete a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseToolset.Move` | `DANGEREUX_UNTESTE` | Move/rename a .verse file, or a directory whose subtree contains only .verse files. |
| `VerseToolset.Replace` | `DANGEREUX_UNTESTE` | Replace OldString with NewString in a .verse file. |
| `VerseToolset.WriteFile` | `DANGEREUX_UNTESTE` | Create, overwrite, or edit a region of a .verse file. |
| `WidgetAnimationToolset.AddWidgetToAnimation` | `DANGEREUX_UNTESTE` | Ajouter un UWidget (ou un UPanelSlot avec du contenu non nul) comme liaison possessible sur une animation de w |
| `WidgetAnimationToolset.CreateWidgetAnimation` | `DANGEREUX_UNTESTE` | Créer une nouvelle UWidgetAnimation sur un blueprint de widget et renvoyer son résumé. Le retour vide de FWidg |
| `WidgetAnimationToolset.RemoveWidgetAnimation` | `DANGEREUX_UNTESTE` | Supprimer une animation d'un blueprint de widget |
| `WidgetAnimationToolset.RemoveWidgetBinding` | `DANGEREUX_UNTESTE` | Supprimer une liaison (par GUID) d'une animation de widget. Supprimer à la fois l'entrée possessible de MovieS |
| `WidgetAnimationToolset.RenameWidgetAnimation` | `DANGEREUX_UNTESTE` | Renommer une animation. NewName ne doit pas entrer en collision avec une animation existante sur le blueprint. |
| `WidgetAnimationToolset.SetWidgetAnimationDisplayLabel` | `DANGEREUX_UNTESTE` | Définir l'étiquette d'affichage destinée à l'utilisateur affichée dans le panneau Animations |
| `WidgetAnimationToolset.SetWidgetAnimationLength` | `DANGEREUX_UNTESTE` | Définir la longueur de lecture de l'animation en secondes. Met à jour la plage de lecture de MovieScene pour [ |

## À examiner · Autres outils exposés par UEFN (`11_autres_a_trier` — 166 outils)
*Responsable : À classifier manuellement*

| Outil MCP | Statut oct. | Motif / Rôle |
| --- | --- | --- |
| `MVVMToolset.AddViewCondition` | `NOUVEAU` | Ajouter une condition à la vue du blueprint de widget : lorsque la valeur source change et compare true au par |
| `MVVMToolset.ClearConversionFunctionArgumentPath` | `NOUVEAU` | Supprimer le chemin de propriété lié à une broche d'entrée de la fonction de conversion d'une liaison, en réta |
| `MVVMToolset.SetConversionFunctionArgumentLiteral` | `NOUVEAU` | Définir une valeur littérale sur une broche d'entrée de la fonction de conversion d'une liaison, puis recompil |
| `MVVMToolset.SetEventBindingArgumentLiteral` | `NOUVEAU` | Définir une valeur littérale sur une broche d'entrée d'une liaison d'événement, puis recompiler le blueprint d |
| `MVVMToolset.SetViewConditionOperation` | `NOUVEAU` | Définir la comparaison d'une condition existante, puis compiler le blueprint de widget ; les erreurs de compil |
| `SequencerConditionTools.clear_section_condition` | `NOUVEAU` | Remove the condition from a section. |
| `SequencerConditionTools.clear_track_condition` | `NOUVEAU` | Remove the condition from a track. |
| `SequencerConditionTools.clear_track_row_condition` | `NOUVEAU` | Remove the condition from a specific track row. |
| `SequencerConditionTools.set_section_condition` | `NOUVEAU` | Set a condition on a section.  Common condition classes: - /Script/MovieSceneTracks.MovieScenePlatformConditio |
| `SequencerConditionTools.set_track_condition` | `NOUVEAU` | Set a condition on a track. |
| `SequencerConditionTools.set_track_row_condition` | `NOUVEAU` | Set a condition on a specific track row. |
| `SequencerControlRigTools.add_layer_from_selection` | `NOUVEAU` | Add an animation layer from the currently selected objects in Sequencer. |
| `SequencerControlRigTools.bake_space` | `NOUVEAU` | Bake Control Rig controls' space over a frame range. |
| `SequencerControlRigTools.bake_to_control_rig` | `NOUVEAU` | Bake existing animation on a binding into a Control Rig track. |
| `SequencerControlRigTools.blend_values_on_selected` | `NOUVEAU` | Perform a blend operation on selected keys or controls. |
| `SequencerControlRigTools.clear_selection` | `NOUVEAU` | Clear the current Control Rig control selection. |
| `SequencerControlRigTools.collapse_anim_layers` | `NOUVEAU` | Collapse all sections and layers on a Control Rig track into one section. |
| `SequencerControlRigTools.find_or_create_track` | `NOUVEAU` | Add a Control Rig track to a binding using a Control Rig asset.  This is the standard way to add a Control Rig |
| `SequencerControlRigTools.frame_selection` | `NOUVEAU` | Frame the viewport to the current Control Rig control selection. |
| `SequencerControlRigTools.hide_all_controls` | `NOUVEAU` | Hide all controls on a Control Rig section (mask everything). |
| `SequencerControlRigTools.import_fbx_to_rig` | `NOUVEAU` | Import an FBX file onto a Control Rig track. |
| `SequencerControlRigTools.is_fk_control_rig` | `NOUVEAU` | Check if a Control Rig is an FK Control Rig. |
| `SequencerControlRigTools.is_layered_control_rig` | `NOUVEAU` | Check if a Control Rig in the sequence is in layered mode. |
| `SequencerControlRigTools.key_controls` | `NOUVEAU` | Key the specified controls on the section at the current Sequencer time. |
| `SequencerControlRigTools.key_controls_at_frames` | `NOUVEAU` | Key the specified controls at specific frame numbers. |
| `SequencerControlRigTools.load_anim_into_rig` | `NOUVEAU` | Load an animation sequence into a Control Rig section.  Finds the skeletal mesh component from the binding ass |
| `SequencerControlRigTools.merge_anim_layers` | `NOUVEAU` | Merge specified animation layers into one.  Merges onto the layer with the lowest index. |
| `SequencerControlRigTools.mirror_selected_controls` | `NOUVEAU` | Apply a mirrored pose to the currently selected controls. |
| `SequencerControlRigTools.reorder_anim_layers` | `NOUVEAU` | Move an animation layer from one index to another.  Cannot move the base layer (index 0). |
| `SequencerControlRigTools.select_control` | `NOUVEAU` | Select or deselect a control on a Control Rig. |
| `SequencerControlRigTools.select_mirrored_controls` | `NOUVEAU` | Select the mirrored counterparts of the currently selected controls.  Replaces the current selection with mirr |
| `SequencerControlRigTools.set_anim_mode_settings` | `NOUVEAU` | Write one or more Animation Mode editor display preferences.  Writing a bool preference broadcasts OnSettingsC |
| `SequencerControlRigTools.set_bool` | `NOUVEAU` | Set a bool control value at a specific frame. |
| `SequencerControlRigTools.set_controls_mask` | `NOUVEAU` | Set the visibility mask for the specified controls on a section. |
| `SequencerControlRigTools.set_euler_transform` | `NOUVEAU` | Set an EulerTransform control value at a specific frame. |
| `SequencerControlRigTools.set_float` | `NOUVEAU` | Set a float control value at a specific frame. |
| `SequencerControlRigTools.set_int` | `NOUVEAU` | Set an integer control value at a specific frame. |
| `SequencerControlRigTools.set_layered_mode` | `NOUVEAU` | Set a Control Rig track to layered or absolute mode. |
| `SequencerControlRigTools.set_position` | `NOUVEAU` | Set a position control value at a specific frame. |
| `SequencerControlRigTools.set_priority_order` | `NOUVEAU` | Set the evaluation priority order of a Control Rig track. |
| `SequencerControlRigTools.set_rotator` | `NOUVEAU` | Set a rotator control value at a specific frame. |
| `SequencerControlRigTools.set_scale` | `NOUVEAU` | Set a scale control value at a specific frame. |
| `SequencerControlRigTools.set_space` | `NOUVEAU` | Set the space for a Control Rig control at a given frame. |
| `SequencerControlRigTools.set_transform` | `NOUVEAU` | Set a transform value on a Control Rig control and optionally key it.  Uses ControlRigSequencerLibrary.set_loc |
| `SequencerControlRigTools.set_vector2d` | `NOUVEAU` | Set a Vector2D control value at a specific frame. |
| `SequencerControlRigTools.set_world_transform` | `NOUVEAU` | Set a control's world-space transform at a specific frame. |
| `SequencerControlRigTools.show_all_controls` | `NOUVEAU` | Show all controls on a Control Rig section (unmask everything). |
| `SequencerControlRigTools.snap_control_rig` | `NOUVEAU` | Snap Control Rig controls to a target actor over a frame range. |
| `SequencerControlRigTools.tween_control_rig` | `NOUVEAU` | Perform a tween operation on a Control Rig at the current Sequencer time.  The tween blends between the previo |
| `SequencerControlRigTools.zero_transforms` | `NOUVEAU` | Reset Control Rig transforms to their default (usually zero) values. |
| `SequencerCustomBindingTools.convert_to_custom_binding` | `NOUVEAU` | Convert a binding to a custom binding type. |
| `SequencerCustomBindingTools.convert_to_possessable` | `NOUVEAU` | Convert a spawnable binding to a possessable. |
| `SequencerCustomBindingTools.convert_to_spawnable` | `NOUVEAU` | Convert a possessable binding to a spawnable. |
| `SequencerCustomBindingTools.save_default_spawnable_state` | `NOUVEAU` | Save the current state of a spawnable as its default. |
| `SequencerImportExportTools.export_anim_sequence` | `NOUVEAU` | Export animation from a sequence binding to an AnimSequence asset.  Preconditions (checked explicitly so failu |
| `SequencerImportExportTools.import_fbx` | `NOUVEAU` | Import FBX data into a level sequence. |
| `SequencerImportExportTools.link_anim_sequence` | `NOUVEAU` | Link an AnimSequence asset to a level sequence binding.  When the sequence is modified, the linked AnimSequenc |
| `SequencerKeyframingTools.add_key_bool` | `NOUVEAU` | Add a bool key to a channel on a section. |
| `SequencerKeyframingTools.add_key_float` | `NOUVEAU` | Add a float key to a channel on a section. |
| `SequencerKeyframingTools.add_key_integer` | `NOUVEAU` | Add an integer key to a channel on a section. |
| `SequencerKeyframingTools.add_key_string` | `NOUVEAU` | Add a string key to a channel on a section. |
| `SequencerKeyframingTools.bake_channel_keys` | `NOUVEAU` | Bake a channel's values over a frame range.  Evaluates the channel curve at every frame in the range and retur |
| `SequencerKeyframingTools.close_curve_editor` | `NOUVEAU` | Close the Sequencer Curve Editor panel. |
| `SequencerKeyframingTools.curve_editor_empty_selection` | `NOUVEAU` | Clear all key selection in the Curve Editor. |
| `SequencerKeyframingTools.curve_editor_select_keys` | `NOUVEAU` | Select keys by index in the Curve Editor. |
| `SequencerKeyframingTools.is_curve_editor_open` | `NOUVEAU` | Check whether the Curve Editor panel is currently open. |
| `SequencerKeyframingTools.is_curve_shown` | `NOUVEAU` | Check if a curve is visible in the Curve Editor. |
| `SequencerKeyframingTools.open_curve_editor` | `NOUVEAU` | Open the Sequencer Curve Editor panel. |
| `SequencerKeyframingTools.select_channels` | `NOUVEAU` | Set the channel selection in the Sequencer editor. |
| `SequencerKeyframingTools.set_default_value` | `NOUVEAU` | Set the default value of a channel. |
| `SequencerKeyframingTools.show_curve` | `NOUVEAU` | Show or hide a curve in the Curve Editor. |
| `SequencerOutlinerTools.expand_all_outliner_nodes` | `NOUVEAU` | Expand or collapse every node in the open sequence's outliner. |
| `SequencerOutlinerTools.is_node_expanded` | `NOUVEAU` | Check whether an outliner node is expanded. |
| `SequencerOutlinerTools.is_node_expanded_by_path` | `NOUVEAU` | Check whether the outliner node at the given path is expanded. |
| `SequencerOutlinerTools.set_node_deactivated` | `NOUVEAU` | Deactivate or reactivate outliner nodes. |
| `SequencerOutlinerTools.set_node_expanded` | `NOUVEAU` | Expand or collapse outliner nodes. |
| `SequencerOutlinerTools.set_node_locked` | `NOUVEAU` | Lock or unlock outliner nodes for editing. |
| `SequencerOutlinerTools.set_node_muted` | `NOUVEAU` | Mute or unmute outliner nodes. |
| `SequencerOutlinerTools.set_node_pinned` | `NOUVEAU` | Pin or unpin outliner nodes. |
| `SequencerOutlinerTools.set_node_solo` | `NOUVEAU` | Solo or unsolo outliner nodes. |
| `SequencerOutlinerTools.set_nodes_expanded_by_path` | `NOUVEAU` | Expand or collapse outliner nodes addressed by path name. |
| `SequencerOutlinerTools.set_outliner_selection` | `NOUVEAU` | Set the outliner selection. |
| `SequencerTools.add_actors` | `NOUVEAU` | Add actors from the level to the currently open sequence. |
| `SequencerTools.add_actors_by_name` | `NOUVEAU` | Add actors to the sequence by their names in the level.  Finds actors by label in the current level and adds t |
| `SequencerTools.add_actors_to_binding` | `NOUVEAU` | Add actors to an existing binding. |
| `SequencerTools.add_binding_to_folder` | `NOUVEAU` | Add a binding into a folder for organization. |
| `SequencerTools.add_event_repeater_section` | `NOUVEAU` | Add an event repeater section to an event track. |
| `SequencerTools.add_event_trigger_section` | `NOUVEAU` | Add an event trigger section to an event track. |
| `SequencerTools.add_marked_frame` | `NOUVEAU` | Add a marked frame (bookmark) to the sequence. |
| `SequencerTools.add_root_folder` | `NOUVEAU` | Create a new root-level folder in the sequence. |
| `SequencerTools.add_section` | `NOUVEAU` | Add a new section to a track. |
| `SequencerTools.add_spawnable_from_class` | `NOUVEAU` | Create a spawnable binding from an actor class. |
| `SequencerTools.add_spawnable_from_instance` | `NOUVEAU` | Create a spawnable binding from an existing object instance. |
| `SequencerTools.add_track_to_binding` | `NOUVEAU` | Add a track of the given type to a binding. |
| `SequencerTools.add_track_to_folder` | `NOUVEAU` | Add a track into a folder for organization. |
| `SequencerTools.add_track_to_sequence` | `NOUVEAU` | Add a sequence-level (master) track. |
| `SequencerTools.bake_transform` | `NOUVEAU` | Bake transforms for the given bindings at every frame. |
| `SequencerTools.close_sequence` | `NOUVEAU` | Close the currently open level sequence editor. |
| `SequencerTools.copy_bindings` | `NOUVEAU` | Copy one or more bindings to the Sequencer clipboard.  Returns a paste token that can be passed to paste_bindi |
| `SequencerTools.copy_folders` | `NOUVEAU` | Copy one or more folders to the Sequencer clipboard. |
| `SequencerTools.copy_sections` | `NOUVEAU` | Copy one or more sections to the Sequencer clipboard. |
| `SequencerTools.copy_tracks` | `NOUVEAU` | Copy one or more tracks to the Sequencer clipboard. |
| `SequencerTools.create_level_sequence` | `NOUVEAU` | Create a new Level Sequence asset.  Raises if any asset already exists at the given path, rather than overwrit |
| `SequencerTools.empty_selection` | `NOUVEAU` | Clear all selection in the Sequencer editor. |
| `SequencerTools.find_binding_by_name` | `NOUVEAU` | Find a binding by its display name. |
| `SequencerTools.find_binding_by_tag` | `NOUVEAU` | Find the first binding with the given tag in the sequence.  Tags are authored via tag_binding() in this toolse |
| `SequencerTools.find_bindings_by_tag` | `NOUVEAU` | Find all bindings with the given tag in the sequence. |
| `SequencerTools.find_marked_frame_by_label` | `NOUVEAU` | Find a marked frame by label. |
| `SequencerTools.find_tracks_by_type` | `NOUVEAU` | Find all tracks of a specific type on a binding. |
| `SequencerTools.fix_actor_references` | `NOUVEAU` | Attempt to auto-fix broken actor references in the current sequence. |
| `SequencerTools.focus_parent_sequence` | `NOUVEAU` | Navigate up one level in the sub-sequence hierarchy. |
| `SequencerTools.focus_sub_sequence` | `NOUVEAU` | Navigate into a sub-sequence via its sub-section.  Use get_sections() on a sub-track to find the sub-section,  |
| `SequencerTools.force_evaluate` | `NOUVEAU` | Force the Sequencer to evaluate and update the viewport. |
| `SequencerTools.has_section_end_frame` | `NOUVEAU` | Check if a section has a bounded end frame (vs infinite). |
| `SequencerTools.has_section_start_frame` | `NOUVEAU` | Check if a section has a bounded start frame (vs infinite). |
| `SequencerTools.is_playback_range_locked` | `NOUVEAU` | Check if the playback range is locked. |
| `SequencerTools.is_playing` | `NOUVEAU` | Check whether the sequence is currently playing. |
| `SequencerTools.is_sequence_locked` | `NOUVEAU` | Check if the current sequence and its descendants are locked. |
| `SequencerTools.is_track_filter_active` | `NOUVEAU` | Check whether a track filter is currently active. |
| `SequencerTools.open_sequence` | `NOUVEAU` | Open a level sequence asset in the Sequencer editor. |
| `SequencerTools.paste_bindings` | `NOUVEAU` | Paste bindings from the clipboard (or a token returned by copy_bindings). |
| `SequencerTools.paste_folders` | `NOUVEAU` | Paste folders from the clipboard into the sequence. |
| `SequencerTools.paste_sections` | `NOUVEAU` | Paste sections from the clipboard onto the given tracks. |
| `SequencerTools.paste_tracks` | `NOUVEAU` | Paste tracks from the clipboard onto the given bindings. |
| `SequencerTools.pause` | `NOUVEAU` | Pause playback of the current sequence. |
| `SequencerTools.play` | `NOUVEAU` | Start playback of the current sequence. |
| `SequencerTools.play_to` | `NOUVEAU` | Play in real time from the current position to a specific frame, then stop.  Fails, pausing playback, if playb |
| `SequencerTools.rebind_component` | `NOUVEAU` | Rebind component bindings to a named component. |
| `SequencerTools.refresh_sequence` | `NOUVEAU` | Force refresh the Sequencer editor UI on the next tick. |
| `SequencerTools.replace_binding_with_actors` | `NOUVEAU` | Replace all bound actors on a binding with new ones. |
| `SequencerTools.restore_pre_animated_state` | `NOUVEAU` | Restore all pre-animated state captured by the current Sequencer.  Undoes transient evaluation side-effects (e |
| `SequencerTools.select_bindings` | `NOUVEAU` | Set the binding selection in the Sequencer editor. |
| `SequencerTools.select_folders` | `NOUVEAU` | Set the folder selection in the Sequencer editor. |
| `SequencerTools.select_sections` | `NOUVEAU` | Set the section selection in the Sequencer editor. |
| `SequencerTools.select_tracks` | `NOUVEAU` | Set the track selection in the Sequencer editor. |
| `SequencerTools.set_binding_name` | `NOUVEAU` | Set the display name of a binding. |
| `SequencerTools.set_byte_track_enum` | `NOUVEAU` | Configure a byte track to use a specific enum type.  Byte tracks can animate enum properties. Call this after  |
| `SequencerTools.set_clock_source` | `NOUVEAU` | Set the clock source for the sequence. |
| `SequencerTools.set_display_rate` | `NOUVEAU` | Set the display frame rate of a sequence. |
| `SequencerTools.set_evaluation_type` | `NOUVEAU` | Set the evaluation type of a sequence. |
| `SequencerTools.set_loop_mode` | `NOUVEAU` | Enable or disable loop playback. |
| `SequencerTools.set_playback_range` | `NOUVEAU` | Set the playback start and end frames of a sequence. |
| `SequencerTools.set_playback_range_locked` | `NOUVEAU` | Lock or unlock the playback range. |
| `SequencerTools.set_playback_speed` | `NOUVEAU` | Set the playback speed multiplier. |
| `SequencerTools.set_playhead_frame` | `NOUVEAU` | Set the playhead position in display rate frames. |
| `SequencerTools.set_section_animation` | `NOUVEAU` | Set the animation asset on a skeletal animation section.  After adding a MovieSceneSkeletalAnimationTrack and  |
| `SequencerTools.set_section_blend_type` | `NOUVEAU` | Set the blend type of a section.  Valid values: 'Absolute', 'Additive', 'Relative', 'Override'. |
| `SequencerTools.set_section_completion_mode` | `NOUVEAU` | Set the completion mode of a section.  Valid values: 'KeepState', 'RestoreState', 'ProjectDefault'. |
| `SequencerTools.set_section_ease_in` | `NOUVEAU` | Set the ease-in duration of a section in frames.  Enables manual ease override if not already active. |
| `SequencerTools.set_section_ease_out` | `NOUVEAU` | Set the ease-out duration of a section in frames.  Enables manual ease override if not already active. |
| `SequencerTools.set_section_end_bounded` | `NOUVEAU` | Set whether the section end frame is bounded or infinite. |
| `SequencerTools.set_section_post_roll_frames` | `NOUVEAU` | Set the number of frames to post-roll this section after it ends.  Post-roll continues evaluation after the se |
| `SequencerTools.set_section_pre_roll_frames` | `NOUVEAU` | Set the number of frames to pre-roll this section before it starts.  Pre-roll evaluates the section before its |
| `SequencerTools.set_section_range` | `NOUVEAU` | Set the frame range of a section. |
| `SequencerTools.set_section_row_index` | `NOUVEAU` | Set the row index of a section.  Tracks that support multiple rows (e.g. Camera Cut, Skeletal Animation, mixer |
| `SequencerTools.set_section_start_bounded` | `NOUVEAU` | Set whether the section start frame is bounded or infinite. |
| `SequencerTools.set_selection_range` | `NOUVEAU` | Set the selection range (green bar) start and end frames. |
| `SequencerTools.set_sequence_locked` | `NOUVEAU` | Lock or unlock the current sequence and its descendants. |
| `SequencerTools.set_tick_resolution` | `NOUVEAU` | Set the internal tick resolution of a sequence. |
| `SequencerTools.set_track_display_name` | `NOUVEAU` | Set the display name of a track. |
| `SequencerTools.set_track_filter_active` | `NOUVEAU` | Enable or disable a track filter. |
| `SequencerTools.set_view_range` | `NOUVEAU` | Set the visible time range in the Sequencer timeline. |
| `SequencerTools.set_work_range` | `NOUVEAU` | Set the work range of the sequence. |
| `SequencerTools.tag_binding` | `NOUVEAU` | Attach a tag to a binding.  If the tag has not been seen in the sequence before, it is automatically registere |
| `SequencerTools.untag_binding` | `NOUVEAU` | Remove a tag from a binding. |
| `WidgetStaticAnalysisToolset.DescribeWidget` | `NOUVEAU` | Description structurée complète de chaque widget de l’arborescence (ou du sous-arbre dont StartWidget est la r |

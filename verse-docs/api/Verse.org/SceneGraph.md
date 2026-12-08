# `/Verse.org/SceneGraph`

- **Import**: `using { /Verse.org/SceneGraph }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 100

## Types & Declarations

- `enum` **`entity_streaming_policy`** (line 281) — Entity client streaming modes
- `enum` **`children_streaming_policy`** (line 290) — Child entities client streaming modes
- `class` **`execution_listenable`** (line 299) — Users to subscribe to, or await on, a DeltaTime based callback from one of the phases in a component's `TickEvents` object.
- `struct` **`easing_window`** (line 310) — An easing function combined with a relative time window
- `interface` **`easeable`** (line 329) — Interface used to trigger easing behaviors
- `class` **`component`** (line 390) — Base class for authoring logic and data in the SceneGraph. Using components you can author re-usable building blocks of logic and data which can then be added to entities in the scene.  Components are a very low level building block which can be used in many ways. For example: * Exposing engine level concepts like mesh or sound * Adding gameplay capabilities like damage or interaction * Storing an inventory for a character in the game  As components are generic there is no specific way that they must be used. It is up to the needs of your experience if you use one big game component or if you break up logic into many small components.  Classes deriving from component must also specify `<final_super>` to be added to entities. This ensures the class will always derive directly from `component`. Further subclassing of the initial derived component is allowed and does not require specifying `<final_super>` on the derived classes.  Only one instance of a component from each subclass group can be added to an entity at a time. For example, given this group of components, only one light_component can exist on a single entity. To create multiple lights you should use multiple entities.  light_component             := class<final_super>(component){} capsule_light_component     := class<final>(light_component){} directional_light_component := class<final>(light_component){} spot_light_component        := class<final>(light_component){} sphere_light_component      := class<final>(light_component){} rect_light_component        := class<final>(light_component){}  ============================================================================== Component Lifetime  Components move through a series of lifetime functions as they are added to entities, added to the scene, and begin running in the simulation. Components should override these methods to perform setup and run their simulation.  As a component shuts down it will then move through shutdown version of these functions, giving users the opportunity to clean up any retained state on the component before it is disposed . Lifetime Methods: OnAddedToScene OnBeginSimulation -> OnSimulate<suspends> OnEndSimulation OnRemovingFromScene ==============================================================================
- `interface` **`scene_event`** (line 449) — An event which can be sent through the scene graph.
- `class` **`entity`** (line 469) — Entities are the base object in the SceneGraph. * Objects in experiences are constructed of one or more entities. * Entities are hierarchical. You can query your parent using `GetParent` and add child entities using `AddEntities`. * Behavior is added to entities through `component`s. You can add new components using `AddComponents`. * The structure and content of entities is dynamic and be changed at any time through your experience . ============================================================================== Deriving from entity  In the SceneGraph system a class that derives from `entity` is also known as a prefab. Prefabs are useful when you want to spawn/re-use a collection of entities and components many times within your game. Primarily prefabs are authored through the editor, with their Verse classes generated as part of the build into the projects Assets.digest.verse file.  While you can create base prefabs for common game object types like a vehicle or character, we highly recommended that you do not add code directly to the entity class, and instead keep logic in components. Keeping logic and data in components allows you to restructure your prefabs throughout production of your experience, without needing to massively refactor your class structure.
- `class` **`entity_prefab`** (line 552) — Reference type to editor defined prefab. Only generated digest code should reference this type.
- `class` **`entity_handle`** (line 556) — Refers to an entity without granting access to it.
- `class` **`icon_component`** (line 575) — Component that holds an icon for an entity.
- `interface` **`origin`** (line 583) — Interface to provide alternative origin to an entity which is defaulted to its parent. See `transform_component`
- `class` **`entity_origin`** (line 587) — class to provide alternative origin to the 'transform_component' as an entity
- `class` **`rarity`** (line 595) — Rarity may be used by gameplay and presentation systems to classify and rank things.
- `class` **`common_rarity`** (line 600)
- `class` **`uncommon_rarity`** (line 603)
- `class` **`rare_rarity`** (line 607)
- `class` **`epic_rarity`** (line 611)
- `class` **`legendary_rarity`** (line 615)
- `class` **`rarity_component`** (line 620) — Component that denotes the rarity of an entity.
- `class` **`stackable_component`** (line 635) — A component that when attached to an entity allows for it to merge or 'stack' with other entities with compatible components.
- `class` **`change_stack_size_result`** (line 669)
- `class` **`change_max_stack_size_result`** (line 677)
- `interface` **`has_merge_rules`** (line 685) — Merge Rules Interface. Implemented by components that want to participate in entity mergeability checks.
- `class` **`basic_stackable_component`** (line 691)
- `class` **`tick_events`** (line 702) — Describes discrete phases of a frame update. Subscribe to members of the tick_events object to run code before or after the physics system has updated your object, allowing you to affect or react to these updates.
- `class` **`transform_component`** (line 710) — Stores the transforms for an entity, which are used to position the entity.
- `class` **`camera_body`** (line 742) — Camera body settings, e.g. sensor/film settings, shutter speed, etc.
- `class` **`camera_component`** (line 767) — Represents the physical body, lens of the camera and other cinematographic qualities, such as sensor size, aspect ratio lock/constraint, focal length, focus distance, post-process settings, etc.
- `class` **`camera_director_component`** (line 807) — Responsible for selecting a camera and blending when the active camera changes. The execution of the camera director is split into multiple layers.  * The Pre-Camera layer - These modifiers run before everything else and allow default values to be set before the rest of the camera system evaluates. * The Main layer - The camera_component with the highest priority (defined by the priority given to AddCamera) executes here. * The Post-Camera layer - These modifiers run on the accumulated result of the PreCamera and Main layers. This layer runs after any blending that may occur between active cameras, if we are currently transitioning between active camera_components. Intended to be the final Gameplay state of the camera system. * The Presentation layer - These modifiers run on the accumulated result of the PreCamera, Main layer and Post-Camera layers. Intended for cosmetic effects like camera shake, that don't affect gameplay.  Since a camera_director_component is a camera_component, camera directors can be nested. If the active camera is a camera director, then each layer of the entire active camera system will be evaluated in order. The entire Pre-Camera layer of all directors will evaluate, starting with the outermost director. The active camera of the innermost director will then evaluate. The entire Post-Camera layer of all directors will evaluate, starting with the outermost director. The entire Presentation layer of all directors will evaluate, starting with the outermost director.  The CameraModifiers modifier stack that a camera_director_component inherits from camera_component never runs on the cameras added to the director. It only defines the camera that a nested director shows while it has no active camera. That camera starts from the global transform of the director's entity. A director that isn't nested, such as a player's own director, returns control to the game's own camera when it has no cameras, so its CameraModifiers have no effect. To apply modifiers to every camera a director shows, add them to PostCameraModifiers or PresentationCameraModifiers instead.
- `class` **`camera_lens`** (line 838) — Camera lens settings
- `class` **`camera_modifier_stack`** (line 860) — Modifier stack for camera state.
- `class` **`camera_modifier`** (line 866) — Base class for objects that can modify the output state of a camera.
- `enum` **`camera_projection_mode`** (line 871) — Describes the projection mode of a camera: Perspective, or Orthographic.
- `class` **`camera_state`** (line 879) — Represents the entire state of a camera. It is used by the camera modifier API to allow modification of the output state of a camera.
- `enum` **`camera_transition_initial_orientation`** (line 910) — Controls the initial orientation of the incoming camera when a `camera_transition` starts.
- `class` **`camera_transition`** (line 920) — Controls how a camera mode transitions to another.
- `class` **`camera_mode_blend`** (line 931) — Configurable blend between two camera modes.
- `class` **`camera_mode_blend_pop`** (line 935) — Instantly snap to target mode.
- `class` **`camera_mode_blend_linear`** (line 939) — Linear blend between camera modes.
- `class` **`camera_mode_blend_smoothstep`** (line 943) — Camera mode blend that uses the smoothstep function to blend between the two camera modes.
- `class` **`camera_mode_blend_smootherstep`** (line 947) — Camera mode blend that uses the smootherstep function to blend between the two camera modes.
- `class` **`camera_mode_blend_orbit`** (line 951) — Camera mode blend that attempts to orbit around the camera's pivot point.
- `class` **`orthographic_camera_component`** (line 957) — Simple orthographic camera.
- `class` **`perspective_camera_component`** (line 964) — Simple perspective camera.
- `class` **`physical_camera_component`** (line 973) — Camera that is physically based, determining its view properties in a manner more consistent with a physical camera
- `class` **`skeletal_animation`** (line 1008) — A modifier of skeletons, used to animate meshes using skeletal animation
- `struct` **`play_skeletal_animation_result`** (line 1013)
- `class` **`skeleton`** (line 1028) — Skeletons are collections of bones & sets/chains
- `class` **`basic_interactable_component`** (line 1031) — An interactable component with a composable feature set.
- `class` **`interactable_component`** (line 1074) — Used to handle general interaction.
- `class` **`interactable_cooldown`** (line 1115) — Used to set a cooldown when interacted.
- `class` **`interactable_cooldown_per_agent`** (line 1129) — Used to set a cooldown per agent when interacted.
- `class` **`interactable_duration`** (line 1152) — Used to set an interaction duration.
- `class` **`interactable_success_limit`** (line 1170) — Used to set a limit of times to interact.
- `class` **`capsule_light_component`** (line 1183) — A `capsule_light_component` emits light in all directions into the scene from a capsule shaped source with a specified radius and length. A radius and length of 0 makes it a point light. You can use these to simulate any kind of light sources that emit in all directions and need an elongated source shape, such as a long light bulb.
- `enum` **`collision_interaction`** (line 1200) — Specifies how a collision volume pair should interact. See collision_profile.
- `class` **`collision_channel`** (line 1209) — Every volume has a collision channel as part of its collision_profile. It is used to determine how two volumes interact. See collision_profile.
- `class` **`collision_profile`** (line 1219) — A collision profile determines how a volume interacts with other volumes for Overlap queries, Sweep queries, and physics simulation. When two volumes are being tested to see how they interact, the algorithm looks like this: GetInteraction(A:collision_profile, B:collision_profile):collision_interaction = InteractionA = B.GetChannelInteraction(A.Channel) InteractionB = A.GetChannelInteraction(B.Channel) return Min(InteractionA, InteractionB)
- `class` **`stationary`** (line 1234)
- `class` **`dynamic`** (line 1236)
- `class` **`avatar`** (line 1238)
- `class` **`visibility`** (line 1240)
- `class` **`camera`** (line 1242)
- `class` **`physics`** (line 1244)
- `struct` **`overlap_hit`** (line 1274) — The results of an overlap query. See entity.FindOverlapHits(). We will get one overlap_hit for each intersection of any volume in SourceVolumes with any other volume.
- `struct` **`sweep_hit`** (line 1299) — The results of a sweep query. See entity.FindSweepHits(). We will get one sweep_hit for each intersection of any volume in SourceVolumes with any other volume.
- `struct` **`contact_point`** (line 1340)
- `struct` **`collision_hit`** (line 1352) — The result of a collision in the physics engine. See has_collision::GetCollisionEvent()
- `class` **`collision_volume`** (line 1365) — Collision Volumes represent the collision shapes of meshes. They can be detected by Overlap and Sweep queries and generate collisions in the physics simulation.
- `class` **`collision_element`** (line 1379) — Base class for collision_volumes that consist of a single volume with a single collision_profile and collision_material for the whole volume. This covers most volume types used in queries and physics, except compound types like a mesh. A query will always return an element rather than a general volume. For example when colliding with a mesh, the element will be a collision_triangle, which is a collision_element and has a single material, rather than a collision_triangle_mesh, which is not an element and has a material palette.
- `class` **`collision_capsule`** (line 1384) — A collision capsule aligned along the Z axis.
- `class` **`collision_sphere`** (line 1392) — A collision sphere.
- `class` **`collision_point`** (line 1397) — A collision point.
- `class` **`collision_box`** (line 1400) — An axis-aligned collision box.
- `class` **`directional_light_component`** (line 1412) — A `directional_light_component` simulates light that is being emitted from a source that is infinitely far away. This means that all shadows cast by this light will be parallel, making this the ideal choice for simulating sunlight.
- `class` **`easing_function`** (line 1426) — Base class for an animation easing function.
- `class` **`cubic_bezier_easing_function`** (line 1431) — Cubic bezier easing function. See CubicBezierEasingFunctions for some basic easing values.
- `class` **`linear_easing_function`** (line 1443) — `Linear` animations move at a constant speed.
- `class` **`ease_cubic_bezier_easing_function`** (line 1453) — `Ease` animations start slowly, speed up, then end slowly. The speed of the animation is slightly slower at the end than the start.
- `class` **`ease_in_cubic_bezier_easing_function`** (line 1463) — `EaseIn` animations start slow, then speed up towards the end.
- `class` **`ease_out_cubic_bezier_easing_function`** (line 1473) — `EaseOut` animations start fast, then slow down towards the end.
- `class` **`ease_in_out_cubic_bezier_easing_function`** (line 1483) — `EaseInOut` animations are similar to `Ease` but the start and end animation speed is symmetric.
- `class` **`keyframed_movement_playback_mode`** (line 1493) — Controls how the animation plays back.
- `class` **`oneshot_keyframed_movement_playback_mode`** (line 1496) — Play once and stop.
- `class` **`loop_keyframed_movement_playback_mode`** (line 1499) — Play once and repeat indefinitely.
- `class` **`pingpong_keyframed_movement_playback_mode`** (line 1502) — Play continuously reversing direction at each end.
- `class` **`keyframed_movement_delta`** (line 1505) — Represents a change in pose and scale over a duration.
- `class` **`keyframed_movement_component`** (line 1519) — Provides teleportation and simple keyframe-based animation for an entity. Animations play back in the Pre-Physics tick phase. When animating an entity with a parent_constraint, animation will be relative to the parent entity.
- `class` **`light_component`** (line 1573) — Base class for light components in the SceneGraph.  Dependencies: * `transform_component` on the entity positions the light.  Examples of components implementing `light_component`: * `directional_light_component` * `capsule_light_component` * `sphere_light_component` * `rect_light_component` * `spot_light_component`
- `class` **`mesh_component`** (line 1602) — Used to render a `mesh` at the location of this entity. A mesh is a set of polygons that can be used to represent shapes in the world such as: * foliage and terrain decorations * movers (for example, doors and lifts) * procedurally created buildings  Dependencies: * `transform_component` on the entity positions the mesh.
- `class` **`mesh_part_handle`** (line 1632) — Refers to the mesh_component and optional mesh_part at one end of a sweep_hit, overlap_hit or collision_hit, without granting access to them.
- `class` **`occupancy_component`** (line 1636) — A component that lets its entity be occupied by one other entity, and possessed by that occupant's agent.
- `class` **`particle_system_component`** (line 1668) — Used to spawn a `particle_system` at the location of this entity. The `particle_system` will simulate while the `particle_system_component` is in the scene.  Dependencies: * `transform_component` on the entity positions the `particle_system`.
- `class` **`possessable_component`** (line 1709) — Marks an entity that can be possessed by an agent.
- `class` **`rect_light_component`** (line 1732) — A `rect_light_component` emits light into the scene from a rectangular plane with a specified width and height. You can use these to simulate any kind of light sources that have rectangular areas, such as televisions or monitor screens, overhead lighting fixtures, or wall sconces.
- `class` **`sound_component`** (line 1754)
- `class` **`sphere_light_component`** (line 1778) — A `sphere_light_component` emits light in all directions into the scene from a spherical source shape with a specified radius. A radius of 0 makes it a point light. You can use these to simulate any kind of light sources that emit in all directions, such as a light bulb.
- `class` **`spot_light_component`** (line 1795) — A `spot_light_component` emits light from a single point in a cone shape. The shape of the light is defined by two cones: the `InnerConeAngleDegrees` and `OuterConeAngleDegrees`. Within the `InnerConeAngleDegrees` the light achieves full brightness. As you go from the extent of the inner radius to the extents of the `OuterConeAngleDegrees` a falloff takes place, creating a penumbra, or softening around the `spot_light_component`'s disc of illumination. The Radius of the light defines the length of the cones. More simply, this will work like a flash light or stage can light.
- `struct` **`float_range`** (line 1816) — A range with a minimum and maximum value. For a value to fall inside of this range, the min value must be less than or equal to the max value.

## Verse Digest Definition

```verse
SceneGraph<public> := module:
    # Verse path: /Verse.org/SceneGraph
    using {/Verse.org/Native}
    # Verse path: /Verse.org/SceneGraph
    # Entity client streaming modes
    entity_streaming_policy<native><public> := enum:
        # Entity will be spatially loaded.
        Spatial
        # Entity will be non-spatially loaded.
        NonSpatial
        # Entity will be always loaded.
        Persistent

    # Child entities client streaming modes
    children_streaming_policy<native><public> := enum:
        # Child entities are loaded atomically with their parent.
        Atomic
        # Child entities are loaded independently from their parent.
        Discrete

    # Verse path: /Verse.org/SceneGraph
    @predicts_compatible
    # Users to subscribe to, or await on, a DeltaTime based callback from one of the phases in a component's `TickEvents` object.
    execution_listenable<native><public> := class<epic_internal>(listenable(float)):
        # Suspends the current task until resumed by a matching call to `signalable.Signal`. Returns the event `payload`.
        Await<native><override>()<suspends>:float

        # Subscribe a callback function to this TickEvent phase. The input parameter to your function (DeltaTime) is the time that has passed between the last update and the current update.
        Subscribe<native><override>(Callback:type {_(:float):void})<transacts>:cancelable

    using {/Verse.org/Simulation}
    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    # An easing function combined with a relative time window
    easing_window<native><public> := struct<concrete>:
        # Easing function to apply
        (/Verse.org/SceneGraph/easing_window:)Easing<native>:type {_(:float)<reads>:float} = external {}

        @editable
        # Duration of the easing window in seconds
        Duration<native>:float = external {}

        @editable
        # Offset of the easing window in seconds
        # The offset allows the window to be moved later or earlier relative to the easing modifier’s internal timeline.
        # For example, moving the ease-in window later (ie +Offset) would cause the blend to happen later - ie delay it.
        # For -ve offsets to ease-in and +ve offsets to ease-out, this has the effect of allowing ‘frozen’ states of targets
        # to be observed (for time-varying targets).
        Offset<native>:float = external {}

    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    # Interface used to trigger easing behaviors
    easeable<public> := interface<epic_internal>(cancelable):
        # Trigger an ease-out.
        # Triggering an ease-out again when already easing-out, or when fully eased-out has no effect
        (/Verse.org/SceneGraph/easeable:)EaseOut<public>()<transacts>:void

        # Trigger an ease-out. If an easing_window is provided here, then it will override any previously provided window.
        # Triggering an ease-out again when already easing-out, or when fully eased-out has no effect
        (/Verse.org/SceneGraph/easeable:)EaseOut<public>(EaseOutWindow:easing_window)<transacts>:void

    # Verse path: /Verse.org/SceneGraph
    using {/Verse.org/Colors}
    using {/Verse.org/Assets}
    using {/Verse.org/SpatialMath}
    using {/Verse.org/Simulation/Tags}
    # Base class for authoring logic and data in the SceneGraph. Using components you
    # can author re-usable building blocks of logic and data which can then be added to
    # entities in the scene.
    # 
    # Components are a very low level building block which can be used in many ways.
    # For example:
    #   * Exposing engine level concepts like mesh or sound
    #   * Adding gameplay capabilities like damage or interaction
    #   * Storing an inventory for a character in the game
    # 
    # As components are generic there is no specific way that they must be used.
    # It is up to the needs of your experience if you use one big game component
    # or if you break up logic into many small components.
    # 
    # Classes deriving from component must also specify `<final_super>` to be added
    # to entities. This ensures the class will always derive directly from `component`.
    # Further subclassing of the initial derived component is allowed and does not require
    # specifying `<final_super>` on the derived classes.
    # 
    # Only one instance of a component from each subclass group can be added to an entity
    # at a time. For example, given this group of components, only one light_component can
    # exist on a single entity. To create multiple lights you should use multiple entities.
    # 
    #   light_component             := class<final_super>(component){}
    #   capsule_light_component     := class<final>(light_component){}
    #   directional_light_component := class<final>(light_component){}
    #   spot_light_component        := class<final>(light_component){}
    #   sphere_light_component      := class<final>(light_component){}
    #   rect_light_component        := class<final>(light_component){}
    # 
    # ==============================================================================
    # Component Lifetime
    # 
    #   Components move through a series of lifetime functions as they are added
    #   to entities, added to the scene, and begin running in the simulation. Components
    #   should override these methods to perform setup and run their simulation.
    # 
    #   As a component shuts down it will then move through shutdown version of these
    #   functions, giving users the opportunity to clean up any retained state on the
    #   component before it is disposed
    # .
    #   Lifetime Methods:
    #      OnAddedToScene
    #        OnBeginSimulation -> OnSimulate<suspends>
    #        OnEndSimulation
    #      OnRemovingFromScene
    # ==============================================================================
    component<native><public> := class<abstract><unique><castable><final_super_base>:
        # The parent entity of this component.
        #   * Components must have a parent entity pointer provided when being constructed.
        #   * Components cannot be moved between parents.
        Entity<native><public>:entity

        # Called when the component is added to the scene by parenting it under the simulation entity or another entity already in the scene.
        #   * Querying for components in the scene is valid after this phase completes.
        OnAddedToScene<native><native_callable><protected>():void

        # Called when the component begins simulating within the scene.
        #   * Use this to set up TickEvent callbacks or other setup that must be guaranteed to complete immediately.
        #   * `OnAddedToScene` is guaranteed to run before `OnBeginSimulation`.
        OnBeginSimulation<native><native_callable><protected>():void

        # Called when the component begins simulating within the scene.
        #   * Use this to add asynchronous/suspends update logic for a component.
        #   * `OnBeginSimulation` is guaranteed to run before `OnSimulate`.
        #   * `OnSimulate` will be cancelled before `OnEndSimulation`
        OnSimulate<native_callable><protected>()<suspends>:void = external {}

        # Called when the component ends simulation within the scene.
        #   * Simulation ends on a component when the experience resets, the parent entity is removed from the scene.
        #   * Cached TickEvents cancelables should be canceled in `OnEndSimulation`.
        #   * `OnSimulate` task will be canceled before `OnEndSimulation` is called.
        #   * `OnEndSimulation` is only called on components that have already had `OnBeginSimulation` called.
        OnEndSimulation<native><native_callable><protected>():void

        # Called when the component is about to be removed from the scene.
        #   * Components are removed from a scene when the parent entity is removed from the scene.
        #   * `OnRemovingFromScene` is only called on components that have already had `OnAddedToScene` called.
        OnRemovingFromScene<native><native_callable><protected>():void

        # Removes the component from the entity.
        #   * Removed components are removed from the scene and can only be added back to the same entity.
        #   * Flows through `OnEndSimulation`-> `OnRemovingFromScene`.
        RemoveFromEntity<native><final><public>():void

        # Succeeds if the component is currently in the scene.
        #   * After `OnAddedToScene` is called this call succeeds.
        #   * After `OnRemovingFromScene` is called this call fails.
        IsInScene<native><final><public>()<decides><reads>:void

        # Succeeds if the component is currently simulating.
        #   * After `OnBeginSimulation` is called this call succeeds.
        #   * After `OnEndSimulation` is called this call fails.
        IsSimulating<native><final><public>()<decides><reads>:void

        # Set callbacks to `TickEvents.PrePhysics` and `TickEvents.PostPhysics` to receive per-frame updates before and after physics is updated on your object.
        var<private> TickEvents<protected>:tick_events = external {}

        # Send a scene event to this component, invoking OnReceive.  Returns true if any participant consumed the event.
        SendDown<native><native_callable><final><public>(SceneEvent:scene_event):logic

        @available {MinUploadedAtFNVersion := 4000}
        # Respond to a scene event. Return true to consume the event and halt propagation to the next entity.
        OnReceive<native_callable><protected>(SceneEvent:scene_event):logic = external {}

    # An event which can be sent through the scene graph.
    scene_event<native><public> := interface:

    # Entities are the base object in the SceneGraph.
    #   * Objects in experiences are constructed of one or more entities.
    #   * Entities are hierarchical. You can query your parent using `GetParent` and add child entities using `AddEntities`.
    #   * Behavior is added to entities through `component`s. You can add new components using `AddComponents`.
    #   * The structure and content of entities is dynamic and be changed at any time through your experience
    # .
    # ==============================================================================
    # Deriving from entity
    # 
    #   In the SceneGraph system a class that derives from `entity` is also known as a prefab. Prefabs are useful when you
    #   want to spawn/re-use a collection of entities and components many times within your game. Primarily prefabs are
    #   authored through the editor, with their Verse classes generated as part of the build into the projects
    #   Assets.digest.verse file.
    # 
    #   While you can create base prefabs for common game object types like a vehicle or character, we highly recommended
    #   that you do not add code directly to the entity class, and instead keep logic in components. Keeping logic and data in
    #   components allows you to restructure your prefabs throughout production of your experience, without needing to massively
    #   refactor your class structure.
    entity<native><public> := class<concrete><unique><transacts><castable>(has_tags, @available {MinUploadedAtFNVersion := 4400} origin):
        # Returns the parent entity of this entity.
        #   * The parent entity controls the lifetime of its child entities and components. When an entity
        #     is removed from the scene, all its child entities and components will be removed as well.
        #   * Method fails if there is currently no parent entity.
        GetParent<native><final><public>()<decides><reads>:entity

        # Removes this entity from its parent. This is used to remove entities from the scene.
        #   * Components on this entity and its children will run through `OnEndSimulation` -> `OnRemovingFromScene`.
        #   * Entity can be added back later by using `NewParent.AddEntities`.
        RemoveFromParent<native><final><public>():void

        # Adds the provided entities as children of this entity.
        #   * If child entity already has a parent, removes the entity from its current parent and adds it to the new one.
        #   * Added child entities will move through their lifetime methods until they match the state of the new parent.
        AddEntities<native><final><public>(NewChildEntities:[]entity):void

        # Returns the child entities belonging to this entity which are accessible from the calling context.
        #   * This method only gets the direct entity children. To query multiple levels down the entity structure use
        #     the Find* query methods instead.
        GetEntities<native><final><public>()<reads>:[]entity

        # Succeeds and returns the child component of type `component_type` if it exists and is accessible from the calling context.
        #   Note: When called during the AddedToScene or BeginSimulation phase, it will make sure the returned component has achieved the corresponding phase.
        #   Fails if no component of `component_type` exists or can be accessed.
        GetComponent<native><final><public>(component_type:castable_subtype(component))<decides><reads>:component_type

        # Returns the child components belonging to this entity which are accessible from the calling context.
        GetComponents<native><final><public>()<reads>:[]component

        # Adds the provided components to the entity.
        #   * A component should only be added to the entity it was constructed with. Adding it to a different entity is not supported and should not be relied upon.
        #   * If a component is not allowed to be added to this entity it is skipped.
        #   Note: When called during the AddedToScene or BeginSimulation phase, it will make sure the added component has achieved the corresponding phase.
        #   * Components are added following these rules:
        #       1. All components are added to the entity child list.
        #       2. All components have `OnAddedToScene` called (if this entity is in the scene).
        #       3. All components have `OnBeginSimulation` called (if this entity is simulating).
        AddComponents<native><final><public>(Components:[]component):void

        @available {MinUploadedAtFNVersion := 4400}
        # Returns the global transform of this entity so that it can be used directly as the origin of another entity. See `transform_component`.
        GetTransform<override>()<transacts>:(/Verse.org/SpatialMath:)transform = external {}

        # Send a scene event to this entity and then up the hierarchy. First, SendDown/OnReceive will be invoked on each component on this entity. Next, SendUp will be invoked on this entity's parent. Consuming the event at any point will halt propagation. Returns true if any participant consumed the event.
        SendUp<native><native_callable><final><public>(SceneEvent:scene_event):logic

        # Send a scene event to this entity and then down the hierarchy. First, SendDown/OnReceive will be invoked on each component on this entity. Next, SendDown will be invoked on each child entity.  Consuming the event at any point will halt propagation. Returns true if any participant consumed the event.
        SendDown<native><native_callable><final><public>(SceneEvent:scene_event):logic

        # Adds a `tag` instance to this entity. Returns a `tag_key` that is uniquely associated with the added instance.
        AddTag<override><native><final>(Tag:tag)<transacts>:tag_key

        # Removes the tag instance associated with the `tag_key`, succeeds if an instance was removed, fails otherwise.
        RemoveTag<override><native><final>(Key:tag_key)<transacts><decides>:void

        # Removes all tag instances of type `tag_type`, succeeds if at least one instance was removed, fails otherwise.
        RemoveAllTags<override><native><final>(tag_type:castable_subtype(tag))<transacts><decides>:void

        # Removes all tag instances that are not of type `tag_type`, succeeds if at least one instance was removed, fails otherwise.
        RemoveAllTagsExcept<override><native><final>(tag_type:castable_subtype(tag))<transacts><decides>:void

        # Removes all tag instances that are not of any of the types in `tag_types`, succeeds if at least one instance was removed, fails otherwise.
        RemoveAllTagsExcept<override><native><final>(tag_types:[]castable_subtype(tag))<transacts><decides>:void

        # Succeeds if at least one tag of type `tag_type` is found in this container, fails otherwise.
        ContainsTag<override><native><final>(tag_type:castable_subtype(tag))<decides><reads>:void

        # Fails if at least one type in `tag_types` cannot be found in this container, succeeds otherwise. Note that this means that if `tag_types` is empty this call succeeds.
        ContainsAllTags<override><native><final>(tag_types:[]castable_subtype(tag))<decides><reads>:void

        # Succeeds if at least of the types in `tag_types` is found in this container, fails otherwise. Note that this means that if `tag_types` is empty this call fails.
        ContainsAnyTag<override><native><final>(tag_types:[]castable_subtype(tag))<decides><reads>:void

    @available {MinUploadedAtFNVersion := 4400}
    # Succeeds if the entity is currently in the scene.
    #   * Succeeds once the entity is added under the simulation entity or under another entity already in the scene.
    #   * Fails once the entity, or an entity above it, is removed from the scene with `RemoveFromParent`.
    #   * Callable from <predicts> code: code that keeps a reference to an entity can check it before it reads the entity.
    (InEntity:entity).IsInScene<native><public>()<decides><reads>:void

    @predicts_compatible
    # Reference type to editor defined prefab. Only generated digest code should reference this type.
    entity_prefab<native><public> := class<computes><epic_internal>:

    @available {MinUploadedAtFNVersion := 4300}
    # Refers to an entity without granting access to it.
    entity_handle<public> := class<computes><epic_internal>:
        # Returns the entity this handle refers to. Fails if the entity is not accessible.
        GetEntity<public>()<decides><reads>:entity = external {}

    @available {MinUploadedAtFNVersion := 4400}
    @experimental
    # Returns a handle that refers to the `Target` entity.
    MakeEntityHandle<constructor><public>(Target:entity)<computes>:entity_handle = external {}

    # Finds all descendant entities including `InEntity` that has any tags of type `tag_type`.
    # When querying from the simulation entity, the simulation entity itself is not included in the results.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindDescendantEntitiesWithTag<native><public>(tag_type:castable_subtype(tag))<transacts>:generator(entity)

    # Finds all ancestor entities to `InEntity` that has any tags of type `tag_type`.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindAncestorEntitiesWithTag<native><public>(tag_type:castable_subtype(tag))<transacts>:generator(entity)

    # Component that holds an icon for an entity.
    icon_component<native><public> := class<final_super>(component, has_icon):
        var Icon<override>:texture = external {}

        OnBeginSimulation<override>():void = external {}

        OnEndSimulation<override>():void = external {}

    # Interface to provide alternative origin to an entity which is defaulted to its parent. See `transform_component`
    origin<native><public> := interface<epic_internal>:
        GetTransform<native_callable><public>()<transacts>:(/Verse.org/SpatialMath:)transform

    # class to provide alternative origin to the 'transform_component' as an entity
    entity_origin<native><public> := class<final>(origin):
        @editable
        Entity<native><public>:entity

        GetTransform<override>()<transacts>:(/Verse.org/SpatialMath:)transform = external {}

    @available {MinUploadedAtFNVersion := 4000}
    # Rarity may be used by gameplay and presentation systems to classify and rank things.
    rarity<native><public> := class<castable><concrete><unique><allocates>:
        @editable
        Color<native><public>:color = external {}

    @available {MinUploadedAtFNVersion := 4000}
    common_rarity<public> := class<allocates>(rarity):

    @available {MinUploadedAtFNVersion := 4000}
    uncommon_rarity<public> := class<allocates>(common_rarity):
        Color<override>:color = external {}

    @available {MinUploadedAtFNVersion := 4000}
    rare_rarity<public> := class<allocates>(uncommon_rarity):
        Color<override>:color = external {}

    @available {MinUploadedAtFNVersion := 4000}
    epic_rarity<public> := class<allocates>(rare_rarity):
        Color<override>:color = external {}

    @available {MinUploadedAtFNVersion := 4000}
    legendary_rarity<public> := class<allocates>(epic_rarity):
        Color<override>:color = external {}

    @available {MinUploadedAtFNVersion := 4000}
    # Component that denotes the rarity of an entity.
    rarity_component<native><public> := class<final_super>(component):
        # The rarity of this entity. An entity can have only one rarity.
        var Rarity<public>:rarity = external {}

        OnBeginSimulation<override>():void = external {}

        OnEndSimulation<override>():void = external {}

    # Returns the simulation entity parent for this entity.
    #   * The simulation entity is the rootmost entity in an experience.
    #   * Fails if this entity is not currently in the scene.
    (InEntity:entity).GetSimulationEntity<native><public>()<transacts><decides>:entity

    @available {MinUploadedAtFNVersion := 4000}
    # A component that when attached to an entity allows for it to merge or 'stack' with other entities with compatible components.
    stackable_component<native><public> := class<abstract><final_super>(component):
        @editable_number(int) {MinValue := option {1}}
        # The current amount of this entity held in the stack.
        var<private> StackSize<native><public>:int = external {}

        @editable
        # The maximum amount this component can hold. If unset, it holds an unlimited amount.
        var<private> MaxStackSize<native><public>:?int = external {}

        # Sets the stack size of this component. If the provided stack size is invalid, e.g. negative or exceeding MaxStackSize, stack size will not change.
        SetStackSize<final><native><public>(NewStackSize:int)<transacts>:void

        # Sets the maximum stack size for this component. If NewMaxStackSize is false, stack size is unlimited. If ClampStackSize is true, StackSize will be clamped to NewMaxStackSize.
        SetMaxStackSize<final><native><public>(NewMaxStackSize:?int, ?ClampStackSize:logic = external {})<transacts>:void

        Split<native_callable><public>(Amount:int)<transacts><decides>:entity

        # Succeeds if this entity can be merged into the target entity. Merging an entity with itself will always fail. Note that merging should be checked in both directions!
        CanMergeInto<native_callable><public>(TargetEntity:entity)<decides><reads>:void = external {}

        # Attempts to merge this entity into the specified entity. Fails if entities cannot be merged.
        #  If TargetAmount is specified, only that amount will try to be merged into this entity. By default, the entire stack will try to merge.
        #  If the specified amount is invalid, the merge will fail.
        MergeInto<native_callable><public>(TargetEntity:entity, ?TargetAmount:?int = external {})<transacts><decides>:void = external {}

        ChangeStackSizeEvent<native><final><public>:listenable(change_stack_size_result) = external {}

        ChangeMaxStackSizeEvent<native><final><public>:listenable(change_max_stack_size_result) = external {}

        OnBeginSimulation<override>():void = external {}

        OnEndSimulation<override>():void = external {}

    @available {MinUploadedAtFNVersion := 4000}
    change_stack_size_result<native><public> := class<epic_internal>:
        StackableComponent<native><public>:stackable_component

        PreviousStackSize<native><public>:int

        CurrentStackSize<native><public>:int

    @available {MinUploadedAtFNVersion := 4000}
    change_max_stack_size_result<native><public> := class<epic_internal>:
        StackableComponent<native><public>:stackable_component

        PreviousMaxStackSize<native><public>:?int

        CurrentMaxStackSize<native><public>:?int

    # Merge Rules Interface. Implemented by components that want to participate in entity mergeability checks.
    has_merge_rules<public> := interface<unique>:
        AllowMergeInto<public>(TargetEntity:entity)<decides><reads>:void = external {}

        OnMergeInto<public>(TargetEntity:entity, MergeAmount:int)<transacts>:void = external {}

    @available {MinUploadedAtFNVersion := 4000}
    basic_stackable_component<native><public> := class(stackable_component):
        @editable
        # The prefab used when this entity merges with another or when it is split into a new instance.
        split_prefab_type<native><public>:castable_concrete_subtype(entity) = external {}

        Split<override>(Amount:int)<transacts><decides>:entity = external {}

        # Succeeds if this entity can be merged into the target entity. Merging an entity with itself will always fail.
        CanMergeInto<override>(TargetEntity:entity)<decides><reads>:void = external {}

    # Describes discrete phases of a frame update. Subscribe to members of the tick_events object to run code before or after the physics system has updated your object, allowing you to affect or react to these updates.
    tick_events<native><public> := class<epic_internal>:
        # Listen `PrePhysics` to run your code before the physics system has updated your object this frame.
        PrePhysics<native><public>:execution_listenable = external {}

        # Listen `PostPhysics` to run your code after the physics system has updated your object this frame.
        PostPhysics<native><public>:execution_listenable = external {}

    # Stores the transforms for an entity, which are used to position the entity.
    transform_component<native><public> := class<final><final_super>(component):
        # Current transform of the entity, globally referenced. Any value set at construction will be overrridden with the calculation from the Local Transform
        var GlobalTransform<public>:(/Verse.org/SpatialMath:)transform = external {}

        # LocalTransform to its parent/origin
        var LocalTransform<public>:(/Verse.org/SpatialMath:)transform = external {}

        # alternate origin than the default parent entity
        var Origin<public>:?origin = external {}

    # Returns the global transform of this entity, in the case the entity does not have a transform_component it will return the transform of the first parent that has a transform. From <predicts> code on a client, a transform that follows an origin other than an entity, itself or through an ancestor, refuses the read: a resimulation never rewinds what such an origin follows.
    (InEntity:entity).GetGlobalTransform<native><public>()<transacts>:(/Verse.org/SpatialMath:)transform

    # Returns the local transform of this entity, in the case the entity does not have a transform_component it will return identity
    (InEntity:entity).GetLocalTransform<native><public>()<transacts>:(/Verse.org/SpatialMath:)transform

    # Returns the origin of the entity in any, in the case the entity does not have a transform_component the method will fail
    (InEntity:entity).GetOrigin<native><public>()<transacts><decides>:origin

    # Sets the global transform of this entity, in the case the entity does not have a transform_component it will create one and set its global transform, except from <predicts> code on a client, which can't add one: give the entity its transform_component outside <predicts>. From <predicts> code on a client it moves the local copy, which the replicated transform later confirms or corrects, unless something outside Scene Graph drives that transform, such as a character's movement, or it follows an origin, itself or through an ancestor, where the write is refused.
    (InEntity:entity).SetGlobalTransform<native><public>(NewGlobalTransform:(/Verse.org/SpatialMath:)transform)<transacts>:void

    # Sets the local transform of this entity, in the case the entity does not have a transform_component it will create one and set its local transform
    (InEntity:entity).SetLocalTransform<native><public>(NewLocalTransform:(/Verse.org/SpatialMath:)transform)<transacts>:void

    # Sets the origin of this entity, in the case the entity does not have a transform_component it will create one and set its origin. This method fails if it recognized dependency recursion.
    (InEntity:entity).SetOrigin<native><public>(NewOrigin:origin)<transacts>:void

    # Resets the origin of this entity, which will now default to its parent
    (InEntity:entity).ResetOrigin<native><public>()<transacts>:void
    @available {MinUploadedAtFNVersion := 4110}
    # Camera body settings, e.g. sensor/film settings, shutter speed, etc.
    camera_body<native><public> := class<computes>:
        # Width of camera sensor in millimeters.
        SensorWidthMillimeters<native><public>:float = external {}

        # Height of camera sensor in millimeters.
        SensorHeightMillimeters<native><public>:float = external {}

        # Horizontal offset of camera sensor.
        SensorHorizontalOffsetMillimeters<native><public>:float = external {}

        # Vertical offset of camera sensor.
        SensorVerticalOffsetMillimeters<native><public>:float = external {}

        # The camera sensor sensitivity to light (ISO value, unitless). Only affects exposure while the camera state's `PhysicalCameraWeight` is above `0.5`.
        ISO<native><public>:float = external {}

        # Camera shutter speed, as the time in seconds the shutter stays open for each frame. Only affects exposure while the camera state's `PhysicalCameraWeight` is above `0.5`.
        ShutterSpeed<native><public>:float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Constructor that clones an existing camera_body. Useful for writing camera modifiers as it makes it easier to create a camera_body that is a copy of another with some values modified.
    CloneCameraBody<constructor><public>(CameraBody:camera_body)<computes>:camera_body = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Represents the physical body, lens of the camera and other cinematographic qualities, such as sensor size, aspect ratio lock/constraint, focal length, focus distance, post-process settings, etc.
    camera_component<native><public> := class<final_super><abstract>(component):
        @editable
        # Camera modifiers allow the behavior of a camera to be modified with custom logic.
        # A camera modifier has an Evaluate function that takes in the current state of the camera (taking into account all previously executed modifiers) and returns the desired output camera state
        CameraModifiers<native><public>:modifier_stack(camera_state) = external {}

        @editable
        # Optionally override the near clipping plane distance, in centimeters. If not set then use the default settings.
        var NearClippingPlaneDistance<native><public>:?float = external {}

        # Get transition to use when exiting this camera mode to transition to `DestinationCamera`. `GetExitTransition` of the outgoing `camera_component` will always take precedence over the `GetEnterTransition` of the incoming `camera_component`.
        # Fails if this camera does not provide an exit transition, in which case the transition returned by `GetEnterTransition` of the incoming `camera_component` is used.
        # The default implementation always fails, which is expected to be the most typical use case. Override this function to successfully return a `camera_transition` if you want to explicitly control how this camera transitions out to another.
        GetExitTransition<native_callable><public>(DestinationCamera:camera_component)<transacts><decides>:camera_transition = external {}

        # Get transition to use when entering this camera mode from `SourceCamera`. Only used if `GetExitTransition` of `SourceCamera` fails.
        # Fails if this camera does not provide an enter transition, in which case the camera system instantly transitions to this `camera_component` without a blend.
        # The default implementation never fails, and returns a `camera_transition` with a quick linear blend.
        GetEnterTransition<native_callable><public>(SourceCamera:camera_component)<transacts><decides>:camera_transition = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Responsible for selecting a camera and blending when the active camera changes. 
    # The execution of the camera director is split into multiple layers. 
    #  
    #  * The Pre-Camera layer - These modifiers run before everything else and allow default values to be set before the rest of the camera system evaluates. 
    #  * The Main layer - The camera_component with the highest priority (defined by the priority given to AddCamera) executes here. 
    #  * The Post-Camera layer - These modifiers run on the accumulated result of the PreCamera and Main layers. This layer runs after any blending that may occur between active cameras, if we are currently transitioning between active camera_components. Intended to be the final Gameplay state of the camera system. 
    #  * The Presentation layer - These modifiers run on the accumulated result of the PreCamera, Main layer and Post-Camera layers. Intended for cosmetic effects like camera shake, that don't affect gameplay. 
    # 
    # Since a camera_director_component is a camera_component, camera directors can be nested. 
    # If the active camera is a camera director, then each layer of the entire active camera system will be evaluated in order. 
    # The entire Pre-Camera layer of all directors will evaluate, starting with the outermost director.
    # The active camera of the innermost director will then evaluate.
    # The entire Post-Camera layer of all directors will evaluate, starting with the outermost director.
    # The entire Presentation layer of all directors will evaluate, starting with the outermost director.
    # 
    # The CameraModifiers modifier stack that a camera_director_component inherits from camera_component never runs on the cameras added to the director.
    # It only defines the camera that a nested director shows while it has no active camera. That camera starts from the global transform of the director's entity.
    # A director that isn't nested, such as a player's own director, returns control to the game's own camera when it has no cameras, so its CameraModifiers have no effect.
    # To apply modifiers to every camera a director shows, add them to PostCameraModifiers or PresentationCameraModifiers instead.
    camera_director_component<native><public> := class<final_super>(camera_component):
        @editable
        @available {MinUploadedAtFNVersion := 4230}
        # Modifier stack containing modifiers that should run on the Pre-Camera layer before any camera_components are evaluated.
        # Useful for setting default values that you want to be shared by the entire camera system.
        PreCameraModifiers<native><public>:modifier_stack(camera_state) = external {}

        @editable
        @available {MinUploadedAtFNVersion := 4230}
        # Modifier stack containing modifiers that should run after the Pre-Camera and Main layers (the active camera_component) have been evaluated.
        # In the case where we are blending between cameras, the Post Camera modifiers will run on the blended output state after all blending cameras have been evaluated.
        # The Post Camera layer is useful for modifiers that you don't want to run multiple times when blending. Such as collision detection, or weapon recoil.
        PostCameraModifiers<native><public>:modifier_stack(camera_state) = external {}

        @editable
        @available {MinUploadedAtFNVersion := 4230}
        # Modifier stack containing modifiers that should run after the Pre-Camera, Main and Post-Camera layers.
        # The Presentation layer is intended to be used for purely cosmetic effects like camera shake. In future the intention is that you can use the PostCameraModifiers layer to define the "Gameplay" state of the camera system (for uses like aiming and character movement).
        # Purely cosmetic effects that you don't want to affect the player's aim or movement direction can live in the Presentation layer.
        PresentationCameraModifiers<native><public>:modifier_stack(camera_state) = external {}

        # Add a camera to the director. The camera with the highest priority will be chosen to be the active camera.
        # Fails if:
        #  * `Camera` is not added to an entity.
        #  * The entity `Camera` is attached to is not in the scene.
        #  * Adding `Camera` would (directly or indirectly) result in this `camera_director_component` being recursively added to itself.
        # Since a `camera_director_component` is a `camera_component`, camera directors can be nested to support more complex scenarios.
        AddCamera<native><public>(Camera:camera_component, Priority:rational)<transacts><decides>:cancelable

    @available {MinUploadedAtFNVersion := 4110}
    # Camera lens settings
    camera_lens<native><public> := class<computes>:
        # Focal length of the lens in millimeters.
        FocalLengthMillimeters<native><public>:float = external {}

        # Aperture of the lens in FStop.
        FStop<native><public>:float = external {}

        # Squeeze factor for anamorphic lenses.
        SqueezeFactor<native><public>:float = external {}

        # Number of blades of diaphragm.
        BladeCount<native><public>:int = external {}

        # Focus distance in centimeters. If not set, then depth of field will be disabled
        FocusDistance<native><public>:?float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Constructor that clones an existing camera_lens. Useful for writing camera modifiers as it makes it easier to create a camera_lens that is a copy of another with some values modified.
    CloneCameraLens<constructor><public>(CameraLens:camera_lens)<computes>:camera_lens = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Modifier stack for camera state.
    camera_modifier_stack<native><public> := class(modifier_stack(camera_state)):
        # Returns a camera_state which is the input evaluated against each modifier in the stack, executed in stack order.
        Evaluate<native><override>(InValue:camera_state)<reads>:camera_state

    @available {MinUploadedAtFNVersion := 4110}
    # Base class for objects that can modify the output state of a camera.
    camera_modifier<native><public> := class(modifier(camera_state)):
        Evaluate<override><native_callable>(InValue:camera_state)<reads>:camera_state = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Describes the projection mode of a camera: Perspective, or Orthographic.
    camera_projection_mode<native><public> := enum<open>:
        # Perspective projection, where objects further from the camera appear smaller. Field of view is controlled by `perspective_camera_component.FieldOfView`.
        Perspective
        # Orthographic projection, where objects appear the same size regardless of their distance from the camera. Visible width is controlled by `orthographic_camera_component.OrthographicProjectionWidth`.
        Orthographic

    @available {MinUploadedAtFNVersion := 4110}
    # Represents the entire state of a camera. It is used by the camera modifier API to allow modification of the output state of a camera.
    camera_state<native><public> := class<final><computes>:
        # Render location of the camera. This render location can be modified by camera directions (like camera shakes), without modifying the physical location of any camera entity.
        RenderLocation<native><public>:(/Verse.org/SpatialMath:)vector3

        # Render rotation of the camera. This render rotation can be modified by camera directions (like camera shakes), without modifying the physical location of any camera entity.
        RenderRotation<native><public>:(/Verse.org/SpatialMath:)rotation

        # Determines how wide the camera projects in orthographic mode, in centimeters - Used only if projection mode is orthographic.
        OrthographicProjectionWidth<native><public>:float = external {}

        # Physical camera body settings.
        Body<native><public>:camera_body = external {}

        # Physical camera lens settings.
        Lens<native><public>:camera_lens = external {}

        # Projection mode - perspective or orthographic.
        ProjectionMode<native><public>:camera_projection_mode = external {}

        # How much to apply physical camera settings, from `0.0` (not applied) to `1.0` (fully applied). Values outside this range are clamped.
        PhysicalCameraWeight<native><public>:float = external {}

        # Near clipping plane distance override, in centimeters. If not set then use the default settings.
        NearClippingPlaneDistance<native><public>:?float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Constructor that clones an existing camera_state. Useful for writing camera modifiers as it makes it easier to create a camera_state that is a copy of another with some values modified.
    CloneCameraState<constructor><public>(CameraState:camera_state)<computes>:camera_state = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Controls the initial orientation of the incoming camera when a `camera_transition` starts.
    camera_transition_initial_orientation<native><public> := enum<open>:
        # Orient the incoming camera in the same direction as the outgoing camera.
        PreviousYawPitch
        # Make the incoming camera point at the same target as the outgoing camera's target on its last frame.
        PreviousAbsoluteTarget
        # Make the incoming camera point at the outgoing camera's target on its last frame, offset by how much the camera's context has moved and turned since that frame.
        PreviousRelativeTarget

    @available {MinUploadedAtFNVersion := 4110}
    # Controls how a camera mode transitions to another.
    camera_transition<native><public> := class<concrete>:
        @editable
        # Controls how the camera transition blends between the outgoing camera and incoming camera.
        Blend<native><public>:camera_mode_blend = external {}

        @editable
        # Sets the duration of the camera transition, in seconds.
        Duration<native><public>:float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Configurable blend between two camera modes.
    camera_mode_blend<native><public> := class<concrete>:

    @available {MinUploadedAtFNVersion := 4110}
    # Instantly snap to target mode.
    camera_mode_blend_pop<native><public> := class<concrete>(camera_mode_blend):

    @available {MinUploadedAtFNVersion := 4110}
    # Linear blend between camera modes.
    camera_mode_blend_linear<native><public> := class<concrete>(camera_mode_blend):

    @available {MinUploadedAtFNVersion := 4110}
    # Camera mode blend that uses the smoothstep function to blend between the two camera modes.
    camera_mode_blend_smoothstep<native><public> := class<concrete>(camera_mode_blend):

    @available {MinUploadedAtFNVersion := 4110}
    # Camera mode blend that uses the smootherstep function to blend between the two camera modes.
    camera_mode_blend_smootherstep<native><public> := class<concrete>(camera_mode_blend):

    @available {MinUploadedAtFNVersion := 4110}
    # Camera mode blend that attempts to orbit around the camera's pivot point.
    camera_mode_blend_orbit<native><public> := class<concrete>(camera_mode_blend):
        # The underlying blend used by the orbit blend. This controls how the interpolation is performed during the orbit blend.
        DrivingBlend<native><public>:camera_mode_blend = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Simple orthographic camera.
    orthographic_camera_component<native><public> := class<final_super>(camera_component):
        @editable
        # Determines how wide the camera projects in orthographic mode, in centimeters
        var OrthographicProjectionWidth<native><public>:float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Simple perspective camera.
    perspective_camera_component<native><public> := class<final_super>(camera_component):
        @editable
        # Horizontal field of view in radians, specified for an aspect ratio of 16:9. This is then used to calculate an effective horizontal field of view for the display’s real aspect ratio. 
        # If for example the screen is an ultrawide (21:9, or 32:9 being common ultrawide aspect ratios), then in practice the actual horizontal field of view will be wider. 
        # This is known as the Hor+ view scaling method and is generally accepted to be the best solution for ultrawide displays.
        var FieldOfView<native><public>:float = external {}

    @available {MinUploadedAtFNVersion := 4110}
    # Camera that is physically based, determining its view properties in a manner more consistent with a physical camera
    physical_camera_component<native><public> := class<final_super>(camera_component):
        # Camera’s body settings.
        #  This contains sensor settings, e.g. film or digital camera sensor, shutter speed, etc
        var Body<public>:camera_body = external {}

        # Lens of the camera
        var Lens<public>:camera_lens = external {}

    # Verse path: /Verse.org/SceneGraph
    # Finds all descendant entities including `InEntity` of type `entity_type`.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindDescendantEntities<native><public>(entity_type:castable_subtype(entity))<transacts>:generator(entity_type)

    # Finds all descendant entities including `InEntity` containing a component of type `component_type`.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindDescendantEntitiesWithComponent<native><public>(component_type:castable_subtype(component))<transacts>:generator(entity)

    # Finds all components attached to descendant entities to and including `InEntity` of type `component_type`.
    # The order of the returned components is unspecified and subject to change.
    (InEntity:entity).FindDescendantComponents<native><public>(component_type:castable_subtype(component))<transacts>:generator(component_type)

    # Finds all ancestor entities to `InEntity` of type `entity_type`.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindAncestorEntities<native><public>(entity_type:castable_subtype(entity))<transacts>:generator(entity_type)

    # Finds all ancestor entities to `InEntity` containing a component of type `component_type`.
    # The order of the returned entities is unspecified and subject to change.
    (InEntity:entity).FindAncestorEntitiesWithComponent<native><public>(component_type:castable_subtype(component))<transacts>:generator(entity)

    # Finds all components attached to ancestor entities to `InEntity` of type `component_type`.
    # The order of the returned components is unspecified and subject to change.
    (InEntity:entity).FindAncestorComponents<native><public>(component_type:castable_subtype(component))<transacts>:generator(component_type)
    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    # A modifier of skeletons, used to animate meshes using skeletal animation
    skeletal_animation<native><public> := class<castable><epic_internal>(modifier(skeleton)):
        Evaluate<native><override>(InValue:skeleton)<reads>:skeleton

    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    play_skeletal_animation_result<public> := struct<epic_internal>:
        # The skeletal_animation that was played
        Animation:skeletal_animation

        # An easeable interface used to control blending
        Easeable:easeable

    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    # Play a skeletal_animation on an entity
    (Entity:entity).PlaySkeletalAnimation<public>(Animation:skeletal_animation, ?EaseInWindow:easing_window = external {}, ?EaseOutWindow:easing_window = external {})<transacts><decides>:play_skeletal_animation_result = external {}

    @available {MinUploadedAtFNVersion := 4100}
    @experimental
    # Skeletons are collections of bones & sets/chains
    skeleton<native><public> := class<epic_internal>:

    # An interactable component with a composable feature set.
    basic_interactable_component<native><public> := class(interactable_component):
        # Attempt to cancel an interaction. Fails if the supplied agent is not currently interacting with the component.
        Cancel<native><public>(Agent:agent)<transacts><decides>:void

        # Attempt to succeed at an interaction. Success will also happen automatically after InteractDuration has elapsed after starting an interaction. Fails if the supplied agent is not currently interacting with the component.
        Succeed<native><public>(Agent:agent)<transacts><decides>:void

        # Get the remaining cooldown of the interactable for the supplied agent. This returns the duration left in seconds of either the shared or per agent cooldown, whichever is greater. Returns the same value when called multiple times within a transaction.
        GetRemainingCooldownDurationAffectingAgent<native><public>(Agent:agent):float

        # The agents which are currently interacting with this interactable.
        var<private> InteractingAgents<native><public>:[]agent = external {}

        @available {MinUploadedAtFNVersion := 4020}
        InteractMessage<override>(Agent:agent)<decides><reads>:message = external {}

        @available {MinUploadedAtFNVersion := 4020}
        @editable
        # Message shown if CanInteract succeeds.
        var CanInteractMessage<public>:message = external {}

        @available {MinUploadedAtFNVersion := 4020}
        @editable
        # Message shown if CanInteract fails.
        var CannotInteractMessage<public>:message = external {}

        @editable
        # Cooldowns begin elapsing on successful interactions. A cooldown which applies for all attempts to interact on this component.
        Cooldown<native><public>:?interactable_cooldown = external {}

        @editable
        # Cooldowns begin elapsing on successful interactions. A cooldown which applies for future attempts to interact on this component by the agent which succeeded.
        CooldownPerAgent<native><public>:?interactable_cooldown_per_agent = external {}

        @editable
        # Success limits prevent new interactions once the component has been successfully interacted with a specified number of times.
        SuccessLimit<native><public>:?interactable_success_limit = external {}

        @editable
        # An interaction with a duration does not succeed until the duration has elapsed, and success is not guaranteed as it can be canceled while the duration is active.
        InteractableDuration<native><public>:?interactable_duration = external {}

    # Used to handle general interaction.
    interactable_component<native><public> := class<final_super>(component, enableable):
        # Enable interaction with the component.
        Enable<native><override>():void

        # Disable interaction with the component. Disabled components do not provide interaction prompts.
        Disable<native><override>():void

        # Succeeds if the component is enabled, fails if it’s disabled.
        IsEnabled<native><override>()<transacts><decides>:void

        # Event fires when a successful interaction starts. Sends the interacting agent. InteractDuration at or below 0 makes this event identical to InteractSucceededEvent.
        StartedEvent<native><public>:listenable(agent) = external {}

        # Event fires when an interaction has completed successfully. Sends the formerly interacting agent. InteractDuration at or below 0 makes this event identical to InteractStartedEvent.
        SucceededEvent<native><public>:listenable(agent) = external {}

        # Event fires when an interaction has ended before completing successfully. Sends the formerly interacting agent. interactable_component cannot be canceled, this event is provided for subclasses to fire where appropriate.
        CanceledEvent<native><public>:listenable(agent) = external {}

        # Attempt to start an interaction. Fails if the agent does not pass the CanInteract function.
        Start<final><public>(Agent:agent)<transacts><decides>:void = external {}

        # Fires the StartedEvent event.
        SignalStartEvent<native><protected>(Agent:agent)<transacts>:void

        # Fires the SucceededEvent event.
        SignalSucceedEvent<native><protected>(Agent:agent)<transacts>:void

        # Fires the CanceledEvent event.
        SignalCancelEvent<native><protected>(Agent:agent)<transacts>:void

        # Called from Start if CanInteract pass successfully to start the interaction. Overriding this function will allow you to create a custom interaction behaviour.
        OnStarted<native><native_callable><protected>(Agent:agent)<transacts><decides>:void

        # Returns whether the specified agent can interact.
        CanInteract<native><native_callable><public>(Agent:agent)<decides><reads>:void

        # Returns an appropriate message to display to players to communicate the current state of the interactable.
        InteractMessage<native><native_callable><public>(Agent:agent)<decides><reads>:message

    # Used to set a cooldown when interacted.
    interactable_cooldown<native><public> := class<concrete>:
        @editable
        # The number of seconds after a successful interaction, before being able to initiate a subsequent interaction for anyone.
        # This is only used if duration is greater than 0.0. Modifying this does not affect the RemainingDuration.
        # When a cooldown starts on the component all other interactions are canceled.
        var Duration<native><public>:float = external {}

        # The remaining cooldown, in seconds, before new interactions can be initiated on this component.
        var<public> RemainingDuration<public>:float = external {}

        # Event which fires when the shared cooldown expires.
        ExpiredEvent<native><public>:listenable(tuple()) = external {}

    # Used to set a cooldown per agent when interacted.
    interactable_cooldown_per_agent<native><public> := class<concrete>:
        @editable
        # The duration in seconds after a successful interaction, before the interacting agent can initiate a subsequent interaction.
        # This is only used if the duration is greater than 0.0. Modifying this does not affect the cooldown remaining for an agent already on cooldown.
        # This property gives other agents time to interact, when there is a limited number of Simultaneous Interactors.
        var Duration<native><public>:float = external {}

        @deprecated {Message := "Use `GetRemainingDurationForAgent` instead."}
        # Deprecated. The cooldown remaining, in seconds, before a particular agent is able to initiate an interaction on this component. Use GetRemainingDurationForAgent instead.
        var<private> RemainingDuration<native><public>:[agent]float = external {}

        # Event which fires when the per agent cooldown expires. Sends the agent which was previously affected by the cooldown.
        ExpiredEvent<native><public>:listenable(agent) = external {}

        @available {MinUploadedAtFNVersion := 4300}
        # Set the remaining per agent cooldown duration in seconds, for the agent supplied.When a cooldown starts on the component for an agent, if there is an in progress interaction for that agent, it is canceled.
        SetRemainingDurationForAgent<final><native><public>(Agent:agent, InRemainingDuration:float)<transacts>:void

        @available {MinUploadedAtFNVersion := 4300}
        # Get the remaining per agent cooldown duration in seconds, for the agent supplied. Returns zero when that agent has no cooldown running.
        GetRemainingDurationForAgent<final><native><public>(Agent:agent)<transacts>:float

    # Used to set an interaction duration.
    interactable_duration<native><public> := class<concrete>:
        # The number of seconds an agent must spend interacting with the object to successfully complete an interaction.
        # 0.0 or less results in an immediate successful interaction.
        # If set during an interaction, the value given will be used for the next interaction and the remaining duration will be updated subtracting the new given value with the current time elapsed.
        # If the subtraction were zero or less it will immediately conclude.
        var InteractDuration<public>:float = external {}

        # The max number of simultaneous interactors. A value of false is unlimited.  This value represents how many agents may have active interactions.
        # If this changes to a value less than the current number of active interactions, those interactions are not canceled but new interactions will not start.
        var MaxSimultaneousInteractors<public>:?int = external {}

        # Returns an agent’s remaining duration, in seconds, for interaction. Fails if the agent is not interacting with this component.Returns the same value when called multiple times within a transaction.
        GetRemainingInteractDurationForAgent<final><native><public>(Agent:agent)<decides><reads>:float

        # Sets an agent’s remaining duration, in seconds, for interaction. Fails if the agent is not interacting with this component.
        SetRemainingInteractDurationForAgent<final><native><public>(Agent:agent, RemainingDuration:float)<transacts>:void

    # Used to set a limit of times to interact.
    interactable_success_limit<native><public> := class<concrete>:
        # The number of times the component can be successfully interacted with. A value of false is unlimited.
        # When SuccessfulInteractionCount reaches MaxSuccessfulInteractions all active interactions are canceled, and the component cannot be interacted with.
        var MaxSuccessfulInteractions<public>:?int = external {}

        # The number of times this component has had a successful interaction.
        var SuccessfulInteractionCount<public>:int = external {}

        # Resets the counter for the times this component has had a successful interaction.
        ClearSuccessfulInteractionCount<native><public>()<transacts>:void

    # A `capsule_light_component` emits light in all directions into the scene from a capsule shaped source with a specified radius and length. A radius and length of 0 makes it a point light. You can use these
    # to simulate any kind of light sources that emit in all directions and need an elongated source shape, such as a long light bulb.
    capsule_light_component<native><public> := class<final>(light_component):
        # Set the visible light intensity emitted in SI unit Candela.
        # Specified before ColorFilter (which multiplies each color component after the intensity calculation and can change the effective intensity of the light).
        var Intensity<public>:float = external {}

        # The bounds of the light's visible influence. This clamping of the light's influence is not physically correct but very important for performance,
        # larger lights cost more. The light falloff is based on Inverse Square law. Towards the tail end of the AttenuationRadius,
        # there is an additional smoothing factor to fade out the light contribution to 0 to avoid a hard cutoff.
        var AttenuationRadius<public>:?float = external {}

        # Radius of the source capsule shape in centimeters around the local Z axis. Note that light shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceRadius<public>:float = external {}

        # Length of the source capsule shape in centimeters along the local Z axis. Note that light shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceLength<public>:float = external {}

    # Specifies how a collision volume pair should interact. See collision_profile.
    collision_interaction<native><public> := enum:
        # The pair will not be detected by Overlap and Sweep queries. The pair will not collide in the physics simulation.
        Ignore
        # The pair will be detected by Overlap and Sweep queries. The pair will not collide in the physics simulation.
        Overlap
        # The pair will be detected by Overlap and Sweep queries. The pair will collide in the physics simulation.
        Block

    # Every volume has a collision channel as part of its collision_profile. It is used to determine how two volumes interact. See collision_profile.
    collision_channel<native><public> := class<concrete><epic_internal>:

    # An alias for the function type used to map a collision_channel to a collision_interaction used by  collision_profile.
    collision_channel_to_interaction<public> := type {_(:collision_channel)<computes>:collision_interaction}

    # A collision profile determines how a volume interacts with other volumes for Overlap queries, Sweep queries, and physics simulation. When two volumes are being tested to see how they interact, the algorithm looks like this:
    #    GetInteraction(A:collision_profile, B:collision_profile):collision_interaction = 
    #        InteractionA = B.GetChannelInteraction(A.Channel) 
    #        InteractionB = A.GetChannelInteraction(B.Channel) 
    #        return Min(InteractionA, InteractionB) 
    collision_profile<native><public> := class<concrete>:
        # The collision channel for the owning object.
        Channel<native><public>:collision_channel = external {}

        # How the owning object should interact with other objects.GetChannelInteraction is a function which maps a collision_channel to a collision_interaction. It can be implemented as an simple sequence of if statements. For example, to block all channels except camera:
        #     BlockAllIgnoreCamera(Channel:collision_channel)<computes>:collision_interaction =
        #         if (CollisionChannels.camera[Channel]):
        #             return collision_interaction.Ignore
        #         return collision_interaction.Block
        #     MyProfile<public>:collision_profile = MakeCollisionProfile(CollisionChannels.dynamic, BlockAllIgnoreCamera)
        GetChannelInteraction<native><public>:collision_channel_to_interaction = external {}

    # Module import path: /Verse.org/SceneGraph/CollisionChannels
    # The set of built-in collision_channels. This is a closed set for now.
    CollisionChannels<public> := module:
        stationary<native><public> := class(collision_channel):

        dynamic<native><public> := class(collision_channel):

        avatar<native><public> := class(collision_channel):

        visibility<native><public> := class(collision_channel):

        camera<native><public> := class(collision_channel):

        physics<native><public> := class(collision_channel):

    # Module import path: /Verse.org/SceneGraph/CollisionProfiles
    # A set of useful collision profiles. New profiles can be created in Verse code
    CollisionProfiles<public> := module:
        # Stationary collision channel, Ignore all channels
        StationaryIgnoreAll<public>:collision_profile = external {}

        # Stationary collision channel, Overlap all channels
        StationaryOverlapAll<public>:collision_profile = external {}

        # Stationary collision channel, Block all channels
        StationaryBlockAll<public>:collision_profile = external {}

        # Dynamic collision channel, Ignore all channels
        DynamicIgnoreAll<public>:collision_profile = external {}

        # Dynamic collision channel, Overlap all channels
        DynamicOverlapAll<public>:collision_profile = external {}

        # Dynamic collision channel, Block all channels
        DynamicBlockAll<public>:collision_profile = external {}

        # Stationary collision channel, Block all channels except visibility (used for e.g., invisible wall, glass)
        StationaryBlockVisible<public>:collision_profile = external {}

        # Visibility collision channel, Overlap all channel (used for e.g., visibility testing)
        VisibilityOverlapAll<public>:collision_profile = external {}

    # The results of an overlap query. See entity.FindOverlapHits(). We will get one overlap_hit for each intersection of any volume in SourceVolumes with any other volume.
    overlap_hit<native><public> := struct<epic_internal>:
        # The source component and volume (query input). For compound inputs (like an entity hierarchy) this will be a component/volume in that hierarchy. The SourceTransform is the transform of SourceVolume used for the overlap test. For single volume inputs like a sphere, the Source volume and transform are just the inputs to the overlap test, and the component is false.
        SourceComponent<native><public>:?component

        # The source volume (query input)
        SourceVolume<native><public>:collision_volume

        # The source volume transform
        SourceGlobalTransform<native><public>:(/Verse.org/SpatialMath:)transform

        # The component that was hit by SourceVolume
        TargetComponent<native><public>:component

        # The volume that was hit by SourceVolume
        TargetVolume<native><public>:collision_element

        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the source end of the hit
        SourceMeshHandle<public>:mesh_part_handle

        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the target end of the hit
        TargetMeshHandle<public>:mesh_part_handle

    # The results of a sweep query. See entity.FindSweepHits(). We will get one sweep_hit for each intersection of any volume in SourceVolumes with any other volume.
    sweep_hit<native><public> := struct<epic_internal>:
        # The source component and volume (query input). For compound inputs (like an entity hierarchy) this will be a component/volume in that hierarchy. The SourceGlobalTransform is the transform of SourceVolume at the start of the sweep. For single volume inputs like a sphere, the volume and transform are just the inputs to the sweep, and the component is false.
        SourceComponent<native><public>:?component

        # The source volume (query input).
        SourceVolume<native><public>:collision_volume

        # The source volume transform at the start of the sweep.
        SourceStartGlobalTransform<native><public>:(/Verse.org/SpatialMath:)transform

        # The world-space translation (relative to SourceStartGlobalTransform) of SourceVolume when it touches TargetVolume.
        SourceHitTranslation<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        # The component that was hit by SourceVolume.
        TargetComponent<native><public>:component

        # The volume that was hit by SourceVolume.
        TargetVolume<native><public>:collision_element

        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the source end of the hit
        SourceMeshHandle<public>:mesh_part_handle

        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the target end of the hit
        TargetMeshHandle<public>:mesh_part_handle

        # The Distance along the sweep at which SourceVolume touches TargetVolume.
        SourceHitDistance<native><public>:float = external {}

        # The point of contact between SourceVolume and TargetVolume.
        ContactPosition<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        # The normal on TargetVolume at the HitPosition.
        ContactNormal<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        # If TargetVolume is a polygonal object (mesh, convex hull, etc.) and the contact point is on an edge or vertex, this is the most-opposing face normal of the faces that share that edge or vertex. Otherwise it is the same as HitNormal.
        ContactFaceNormal<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    contact_point<native><public> := struct<epic_internal>:
        ContactPosition<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        ContactNormal<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        ContactImpulse<native><public>:(/Verse.org/SpatialMath:)vector3 = external {}

        ContactDepth<native><public>:float = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    # The result of a collision in the physics engine. See has_collision::GetCollisionEvent()
    collision_hit<native><public> := struct<epic_internal>:
        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the source end of the hit
        SourceMeshHandle<public>:mesh_part_handle

        @available {MinUploadedAtFNVersion := 4300}
        # Handle to the mesh part on the target end of the hit
        TargetMeshHandle<public>:mesh_part_handle

        # Array of physical contact points between the two meshes/mesh_parts.
        ContactPoints<native><public>:[]contact_point

    # Collision Volumes represent the collision shapes of meshes. They can be detected by Overlap and Sweep queries and generate collisions in the physics simulation.
    collision_volume<native><public> := class<abstract>:
        # Enable/disable collision on this volume.
        var Collidable<public>:logic = external {}

        # Enable/disable spatial queries against this volume.
        var Queryable<public>:logic = external {}

        # Get the transform of this volume in the space of its owner (usually a component on an entity)
        GetLocalTransform<public>()<transacts>:(/Verse.org/SpatialMath:)transform = external {}

        # Set the transform of this volume in the space of its owner (usually a component on an entity)
        SetLocalTransform<public>(NewLocalTransform:(/Verse.org/SpatialMath:)transform)<transacts>:void = external {}

    # Base class for collision_volumes that consist of a single volume with a single collision_profile and collision_material for the whole volume. This covers most volume types used in queries and physics, except compound types like a mesh. A query will always return an element rather than a general volume. For example when colliding with a mesh, the element will be a collision_triangle, which is a collision_element and has a single material, rather than a collision_triangle_mesh, which is not an element and has a material palette.
    collision_element<native><public> := class<abstract>(collision_volume):
        # The collision_profile for this volume.
        var CollisionProfile<public>:collision_profile = external {}

    # A collision capsule aligned along the Z axis.
    collision_capsule<native><public> := class(collision_element):
        # The radius of the capsule
        var Radius<public>:float = external {}

        # The length of the capsule's cylindrical section (distance between the two end cap centers)
        var Length<public>:float = external {}

    # A collision sphere.
    collision_sphere<native><public> := class(collision_element):
        # The radius of the sphere
        var Radius<public>:float = external {}

    # A collision point.
    collision_point<native><public> := class<concrete>(collision_element):

    # An axis-aligned collision box.
    collision_box<native><public> := class(collision_element):
        var Extents<public>:(/Verse.org/SpatialMath:)vector3

    @available {MinUploadedAtFNVersion := 4300}
    # Refers to a component of type `t` without granting access to it.
    component_handle<public>(t:subtype(component)) := class<computes><epic_internal>(entity_handle):
        (/Verse.org/SceneGraph/component_handle:)SceneGraph_component_handle_Variance<private>():tuple(t, t) = external {}

        # Returns the component this handle refers to. Fails if it is unset or not accessible.
        GetComponent<public>()<decides><reads>:t = external {}

    # A `directional_light_component` simulates light that is being emitted from a source that is infinitely far away. This means that all shadows cast by this light will be parallel, making this the ideal choice for simulating sunlight.
    directional_light_component<native><public> := class<final>(light_component):
        # Intensity of the light hitting the surface. In Lux (Lumen per square meter).
        var Illuminance<public>:float = external {}

        # Angle subtended by light source in degrees (also known as angular diameter). Defaults to 0.5357 which is the angle for our sun.
        var SourceAngleDegrees<public>:float = external {}

    # Module import path: /Verse.org/SceneGraph/KeyframedMovement
    # Animate Scene Graph entities with keyframes.
    KeyframedMovement<public> := module:
        using {/Verse.org/Simulation}
        using {/Verse.org/SpatialMath}
        using {/Verse.org/Native}
        # Base class for an animation easing function.
        easing_function<native><public> := class<abstract><computes><epic_internal>:
            Evaluate<native><public>(Input:float):float

        @ignore_constructor_access_specifier
        # Cubic bezier easing function. See CubicBezierEasingFunctions for some basic easing values.
        cubic_bezier_easing_function<native><public> := class<concrete><computes><epic_internal>(easing_function):
            X0<native><public>:float = external {}

            Y0<native><public>:float = external {}

            X1<native><public>:float = external {}

            Y1<native><public>:float = external {}

            Evaluate<native><override>(Input:float):float

        # `Linear` animations move at a constant speed.
        linear_easing_function<native><public> := class<final><concrete><computes>(cubic_bezier_easing_function):
            X0<override>:float = external {}

            Y0<override>:float = external {}

            X1<override>:float = external {}

            Y1<override>:float = external {}

        # `Ease` animations start slowly, speed up, then end slowly. The speed of the animation is slightly slower at the end than the start.
        ease_cubic_bezier_easing_function<native><public> := class<final><concrete><computes>(cubic_bezier_easing_function):
            X0<override>:float = external {}

            Y0<override>:float = external {}

            X1<override>:float = external {}

            Y1<override>:float = external {}

        # `EaseIn` animations start slow, then speed up towards the end.
        ease_in_cubic_bezier_easing_function<native><public> := class<final><concrete><computes>(cubic_bezier_easing_function):
            X0<override>:float = external {}

            Y0<override>:float = external {}

            X1<override>:float = external {}

            Y1<override>:float = external {}

        # `EaseOut` animations start fast, then slow down towards the end.
        ease_out_cubic_bezier_easing_function<native><public> := class<final><concrete><computes>(cubic_bezier_easing_function):
            X0<override>:float = external {}

            Y0<override>:float = external {}

            X1<override>:float = external {}

            Y1<override>:float = external {}

        # `EaseInOut` animations are similar to `Ease` but the start and end animation speed is symmetric.
        ease_in_out_cubic_bezier_easing_function<native><public> := class<final><concrete><computes>(cubic_bezier_easing_function):
            X0<override>:float = external {}

            Y0<override>:float = external {}

            X1<override>:float = external {}

            Y1<override>:float = external {}

        # Controls how the animation plays back.
        keyframed_movement_playback_mode<native><public> := class<abstract><computes><epic_internal>:

        # Play once and stop.
        oneshot_keyframed_movement_playback_mode<native><public> := class<final><concrete><computes>(keyframed_movement_playback_mode):

        # Play once and repeat indefinitely.
        loop_keyframed_movement_playback_mode<native><public> := class<final><concrete><computes>(keyframed_movement_playback_mode):

        # Play continuously reversing direction at each end.
        pingpong_keyframed_movement_playback_mode<native><public> := class<final><concrete><computes>(keyframed_movement_playback_mode):

        # Represents a change in pose and scale over a duration.
        keyframed_movement_delta<native><public> := class<final><concrete>:
            @editable
            # Represents a change in the transform relative to the previous keyframe or initial animation position. Translation and Scale are interpreted additively.
            Transform<native><public>:(/Verse.org/SpatialMath:)transform = external {}

            @editable_number(float) {MinValue := option {0.000000}}
            # Duration of this keyframe in seconds.
            Duration<native><public>:float = external {}

            @editable
            # Easing function to use for playback.
            (/Verse.org/SceneGraph/KeyframedMovement/keyframed_movement_delta:)Easing<native><public>:easing_function = external {}

        # Provides teleportation and simple keyframe-based animation for an entity. Animations play back in the Pre-Physics tick phase. When animating an entity with a parent_constraint, animation will be relative to the parent entity.
        keyframed_movement_component<native><public> := class<final><final_super>(component):
            # Pause movement. Subsequently calling Play() will resume from the point in the animation when it was paused.
            Pause<native><public>():void

            # Begin or resume playback.
            Play<native><public>():void

            # Stop and reset transform to the initial state. Subsequently calling Play() will begin the animation anew.
            Stop<public>():void = external {}

            # Stop and reset transform to the initial state. Subsequently calling Play() will begin the animation anew.
            Stop<native><public>(BlendOutTime:float):void

            # Get the event that fires when the animation is Stopped.
            StoppedEvent<native><public>:listenable(tuple()) = external {}

            # Get the event that fires when the animation begins or resumes Playing.
            PlayedEvent<native><public>:listenable(tuple()) = external {}

            # Get the event that fires when the animation is Paused.
            PausedEvent<native><public>:listenable(tuple()) = external {}

            # Is the animation currently playing?
            IsPlaying<native><public>()<decides><reads>:void

            # Is the animation paused?
            IsPaused<native><public>()<decides><reads>:void

            # Gets the duration in seconds this keyframed movement will take. Fails if a fixed duration is not known (ex: looping animations).
            var<private> Duration<native><public>:?float = external {}

            # Get the event that fires when the animations ends, failing if the animation is of infinite duration
            FinishedEvent<native><public>:listenable(tuple()) = external {}

            # Stop any ongoing animation, sets the animation path and rebases it relative to the actor's current transform. Does not start playing until you call Play().
            SetKeyframes<native><public>(RelativeKeyframes:[]keyframed_movement_delta, PlaybackMode:keyframed_movement_playback_mode):void

            # Is there a valid set of playable keyframes?
            HasValidAnimation<native><public>()<decides><reads>:void

            # Signaled when any keyframe is reached. (Keyframe:int, IsReversed:logic).
            KeyframeReachedEvent<native><public>:listenable(tuple(int, logic)) = external {}

    # Base class for light components in the SceneGraph.
    # 
    # Dependencies:
    #   * `transform_component` on the entity positions the light.
    # 
    # Examples of components implementing `light_component`:
    #   * `directional_light_component`
    #   * `capsule_light_component`
    #   * `sphere_light_component`
    #   * `rect_light_component`
    #   * `spot_light_component`
    light_component<native><public> := class<abstract><final_super><epic_internal>(component, enableable):
        # Whether the light should cast any shadows.
        var CastShadows<public>:logic = external {}

        # Set the filter color of the light. This acts as a colored filter in front of the light source. Note that this can change the light's effective intensity. In normalized range 0-1.
        var ColorFilter<public>:color = external {}

        # Multiplier on specular highlights. Can be used to artistically remove highlights mimicking polarizing filters or photo touch up. Any value besides 1.0 is not physical. 0.0 means no specular contribution from this light.
        var SpecularScale<public>:float = external {}

        # Multiplier on diffuse lighting. Any value besides 1.0 is not physical. 0.0 means no diffuse contribution from this light.
        var DiffuseScale<public>:float = external {}

        # Enables rendering of this light.
        Enable<native><override>():void

        # Disables rendering of this light.
        Disable<native><override>():void

        # Succeeds if the component is enabled, fails if it's disabled.
        IsEnabled<native><override>()<transacts><decides>:void

    # Used to render a `mesh` at the location of this entity. A mesh is a set of polygons that can be used to represent shapes in the world such as:
    #   * foliage and terrain decorations
    #   * movers (for example, doors and lifts)
    #   * procedurally created buildings
    # 
    # Dependencies:
    #   * `transform_component` on the entity positions the mesh.
    mesh_component<native><public> := class<final_super><epic_internal>(component, enableable):
        # Enables rendering of this mesh.
        Enable<native><override>():void

        # Disables rendering of this mesh.
        Disable<native><override>():void

        # Succeeds if the component is enabled, fails if it's disabled.
        IsEnabled<native><override>()<transacts><decides>:void

        # Enable/disable collision on this mesh. If enabled, meshes may collide in the physics simulation.
        var Collidable<public>:logic = external {}

        # Enable/disable spatial queries against this mesh. Disabling this field will also disable EntityEnteredEvent/EntityExitedEvent.
        var Queryable<public>:logic = external {}

        # Enable/disable visibility of this mesh.
        var Visible<public>:logic = external {}

        # When enabled, this mesh's collision can contribute to AI navigation. Still requires collision that blocks pawns. Use with care: NPCs will not route around meshes that do not affect navigation. Server-authoritative: this value is not replicated.
        var CanAffectNavigation<public>:logic = external {}

        # Triggered at the beginning of each tick when another entity first overlaps this entity.
        EntityEnteredEvent<native><public>:listenable(entity) = external {}

        # Triggered at the beginning of each tick when another entity is no longer overlapping this entity
        EntityExitedEvent<native><public>:listenable(entity) = external {}

    @available {MinUploadedAtFNVersion := 4300}
    # Refers to the mesh_component and optional mesh_part at one end of a sweep_hit, overlap_hit or collision_hit, without granting access to them.
    mesh_part_handle<public> := class<computes><final><epic_internal>(component_handle(mesh_component)):

    @available {MinUploadedAtFNVersion := 4400}
    # A component that lets its entity be occupied by one other entity, and possessed by that occupant's agent.
    occupancy_component<native><public> := class<final_super>(possessable_component, enableable):
        # Enable this, allowing it to be occupied.
        Enable<native><override>():void

        # Disable this. A disabled occupancy_component cannot be occupied; an existing occupant is left alone.
        Disable<native><override>():void

        # Succeeds if this is enabled, fails if it's disabled.
        IsEnabled<native><override>()<transacts><decides>:void

        # The entity currently occupying this component.
        var<private> Occupant<native><final><public>:?entity = external {}

        # Clear the occupant. No-op when unoccupied.
        Vacate<final><public>()<transacts>:void = external {}

        # Occupies this with NewOccupant. Fails if this this component is disabled, already occupied.
        Occupy<final><public>(NewOccupant:entity)<transacts><decides>:void = external {}

        # Reports whether this component can be occupied, i.e. not disabled or already occupied.
        CanOccupy<public>(NewOccupant:entity)<decides><reads>:void = external {}

        # Fires when an occupant takes this. Payload is (this component, the occupant entity).
        OccupiedEvent<native><final><public>:listenable(tuple(occupancy_component, entity)) = external {}

        # Fires when an occupant leaves. Payload is (this component, the former occupant entity).
        VacatedEvent<native><final><public>:listenable(tuple(occupancy_component, entity)) = external {}

    # Used to spawn a `particle_system` at the location of this entity. The `particle_system` will simulate while the `particle_system_component` is in the scene.
    # 
    # Dependencies:
    #   * `transform_component` on the entity positions the `particle_system`.
    particle_system_component<native><public> := class<final_super><epic_internal>(component, enableable):
        # Enables the simulation and rendering of this `particle_system`.
        Enable<override><native>():void

        # Disables the simulation and rendering of this `particle_system`.
        Disable<override><native>():void

        # Succeeds if the component is enabled, fails if it’s disabled.
        IsEnabled<override><native>()<transacts><decides>:void

        @editable
        # Controls if the `particle_system_component` should start enabled.
        var<private> Enabled<native><public>:logic = external {}

        Play<native><public>():void

        Stop<native><public>():void

        @editable
        # Controls if the `particle_system_component` should play the simulation automatically when added to the scene, or when enabled from a disabled state.
        var<private> AutoPlay<native><public>:logic = external {}

    # Find all objects in the scene that currently overlap this entity.
    (Entity:entity).FindOverlapHits<public>()<transacts>:generator(overlap_hit) = external {}

    # Find all objects in the scene that would overlap this entity if it were placed at GlobalTransform.
    (Entity:entity).FindOverlapHits<public>(GlobalTransform:(/Verse.org/SpatialMath:)transform)<transacts>:generator(overlap_hit) = external {}

    # Find all objects in the scene that would overlap Volume if they were placed at GlobalTransform. NOTE: This entity defines the context(scene) for the query but does not otherwise take part in the sweep.
    (Entity:entity).FindOverlapHits<public>(GlobalTransform:(/Verse.org/SpatialMath:)transform, Volume:collision_volume)<transacts>:generator(overlap_hit) = external {}

    # Find objects in the scene that would intersect this entity if it were swept from its location along the Displacement vector. Returns the first object interacting as collision_interaction.Block, and all objects interacting as collision_interaction.Overlap encountered before the first block. Hits are sorted by hit distance, so the blocking hit will be last.
    (Entity:entity).FindSweepHits<public>(Displacement:(/Verse.org/SpatialMath:)vector3)<transacts>:generator(sweep_hit) = external {}

    # Find objects in the scene that would intersect this entity if it were swept from GlobalTransform along the Displacement vector. Returns the first object interacting as collision_interaction.Block, and all objects interacting as collision_interaction.Overlap encountered before the first block. Hits are sorted by hit distance, so the blocking hit will be last.
    (Entity:entity).FindSweepHits<public>(Displacement:(/Verse.org/SpatialMath:)vector3, StartGlobalTransform:(/Verse.org/SpatialMath:)transform)<transacts>:generator(sweep_hit) = external {}

    # Find all objects in the scene that would intersect Volume if they were swept from GlobalTransform along the Displacement vector Hits are sorted by hit distance. NOTE: This entity defines the context(scene) for the query but does not otherwise take part in the sweep.
    (Entity:entity).FindSweepHits<public>(Displacement:(/Verse.org/SpatialMath:)vector3, StartGlobalTransform:(/Verse.org/SpatialMath:)transform, Volume:collision_volume)<transacts>:generator(sweep_hit) = external {}

    # Marks an entity that can be possessed by an agent.
    possessable_component<native><public> := class<final_super><epic_internal>(component):
        # Which agent is this entity currently possessed by.
        var<private> Agent<native><final><public>:?agent = external {}

        OnEndSimulation<override>():void = external {}

    # All entities possessed by this agent.
    (InAgent:agent).GetPossessedEntities<public>()<reads>:[]possessable_component = external {}

    # Checks if an entity is possessed.
    (InAgent:agent).IsEntityPossessed<public>(PossessableComponent:possessable_component)<decides><reads>:void = external {}

    @available {MinUploadedAtFNVersion := 3800}
    # Assign the players that this entity will be presented to. False = presentable to everyone, array = presentable to no one.
    (Entity:entity).SetPresentableToPlayers<native><public>(Players:?[]player):void

    @available {MinUploadedAtFNVersion := 3800}
    # Get the players that this entity is currently be presented to. False = presentable to everyone, array = presentable to no one.
    (Entity:entity).GetPresentableToPlayers<native><public>()<transacts>:?[]player

    # A `rect_light_component` emits light into the scene from a rectangular plane with a specified width and height. You can use these
    # to simulate any kind of light sources that have rectangular areas, such as televisions or monitor screens, overhead lighting
    # fixtures, or wall sconces.
    rect_light_component<native><public> := class<final>(light_component):
        # Set the visible light intensity emitted in SI unit Candela.
        # Specified before ColorFilter (which multiplies each color component after the intensity calculation and can change the effective intensity of the light).
        var Intensity<public>:float = external {}

        # The bounds of the light's visible influence, in centimeters. This clamping of the light's influence is not physically correct but very important for performance,
        # larger lights cost more. The light falloff is based on Inverse Square law. Towards the tail end of the AttenuationRadius,
        # there is an additional smoothing factor to fade out the light contribution to 0 to avoid a hard cutoff.
        var AttenuationRadius<public>:?float = external {}

        # The width of the light source rect, in centimeters. Note that light source shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceWidth<public>:float = external {}

        # The height of the light source rect, in centimeters. Note that light source's shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceHeight<public>:float = external {}

        # The angle of the barn door in degrees attached to the light source rect. Clamped between 0.0 and 90.0 degrees.
        var BarnDoorAngleDegrees<public>:float = external {}

        # The length of the barn door attached to the light source rect, in centimeters.
        var BarnDoorLength<public>:float = external {}

    sound_component<native><public> := class<abstract><final_super><epic_internal>(component, enableable):
        @editable
        var<private> AutoPlay<native><public>:logic = external {}

        # Play the sound asset
        Play<native><public>():void

        # Stop the sound asset
        Stop<native><public>():void

        # Enable the sound component.
        Enable<override><native>():void

        # Disable the sound component.
        Disable<override><native>():void

        # Succeeds if the sound component is enabled, fails if it is disabled.
        IsEnabled<override><native>()<transacts><decides>:void

        @editable
        var<private> Enabled<native><public>:logic = external {}

    # A `sphere_light_component` emits light in all directions into the scene from a spherical source shape with a specified radius. A radius of 0 makes it a point light. You can use these
    # to simulate any kind of light sources that emit in all directions, such as a light bulb.
    sphere_light_component<native><public> := class<final>(light_component):
        # Set the visible light intensity emitted in SI unit Candela.
        # Specified before ColorFilter (which multiplies each color component after the intensity calculation and can change the effective intensity of the light).
        var Intensity<public>:float = external {}

        # The bounds of the light's visible influence, in centimeters. This clamping of the light's influence is not physically correct but very important for performance,
        # larger lights cost more. The light falloff is based on Inverse Square law. Towards the tail end of the AttenuationRadius,
        # there is an additional smoothing factor to fade out the light contribution to 0 to avoid a hard cutoff.
        var AttenuationRadius<public>:?float = external {}

        # Radius of the source shape, in centimeters. Note that light shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceRadius<public>:float = external {}

    # A `spot_light_component` emits light from a single point in a cone shape. The shape of the light is defined by two cones: the `InnerConeAngleDegrees`
    # and `OuterConeAngleDegrees`. Within the `InnerConeAngleDegrees` the light achieves full brightness. As you go from the extent of the inner radius to the
    # extents of the `OuterConeAngleDegrees` a falloff takes place, creating a penumbra, or softening around the `spot_light_component`'s disc of
    # illumination. The Radius of the light defines the length of the cones. More simply, this will work like a flash light or stage can light.
    spot_light_component<native><public> := class<final>(light_component):
        # Set the visible light intensity emitted in SI unit Candela.
        # Specified before ColorFilter (which multiplies each color component after the intensity calculation and can change the effective intensity of the light).
        var Intensity<public>:float = external {}

        # The bounds of the light's visible influence, in centimeters. This clamping of the light's influence is not physically correct but very important for performance,
        # larger lights cost more. The light falloff is based on Inverse Square law. Towards the tail end of the AttenuationRadius,
        # there is an additional smoothing factor to fade out the light contribution to 0 to avoid a hard cutoff.
        var AttenuationRadius<public>:?float = external {}

        # Radius of the source shape, in centimeters. Note that light shapes which intersect shadow casting geometry can cause shadowing artifacts.
        var SourceRadius<public>:float = external {}

        # The light's inner cone shaped angle in degrees. Clamped between 0.0 and 80.0.
        var InnerConeAngleDegrees<public>:float = external {}

        # The light's outer cone shaped angle in degrees. Clamped between 1.0 and 80.0.
        var OuterConeAngleDegrees<public>:float = external {}

    @experimental
    # A range with a minimum and maximum value. For a value to fall inside of this range, the min value must be less than or equal to the max value.
    float_range<native><public> := struct<concrete>:
        Minimum<native><public>:float = external {}

        @editable
        Maximum<native><public>:float = external {}
```

# `/Fortnite.com/Characters`

- **Import**: `using { /Fortnite.com/Characters }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 41

## Types & Declarations

- `class` **`fort_boosted_jump_component`** (line 397) — Component encapsulating an amplified launch impulse when jumping from a ledge while sprinting
- `class` **`fort_crouch_component`** (line 420) — Component encapsulating crouch settings to drive Fortnite crouched movement
- `class` **`fort_down_but_not_out_component`** (line 463) — Component encapsulating Down But Not Out settings for a Fortnite character
- `class` **`fort_glide_component`** (line 500) — Component encapsulating a deployable glider providing steerable, speed-limited descent
- `class` **`fort_hurdle_component`** (line 549) — Component encapsulating traversal over low obstacles at full forward speed
- `class` **`fort_jump_component`** (line 572) — Component encapsulating jumping settings to drive Fortnite movement settings
- `class` **`fort_locomotion_component`** (line 601) — Component encapsulating base movement capability: ground speeds and airborne directional control
- `class` **`fort_mantle_component`** (line 656) — Component encapsulating traversal onto ledges above hurdle height
- `class` **`fort_skydive_component`** (line 679) — Component encapsulating free-fall descent with lateral steering and a capped fall speed
- `class` **`fort_slide_component`** (line 734) — Component encapsulating a momentum-preserving slide with optional slide-kick functionality
- `class` **`fort_sprint_component`** (line 759) — Component encapsulating sprint settings to drive Fortnite sprinting movement
- `class` **`fort_strafe_component`** (line 802) — Without this component, characters rotate toward their movement direction. When enabled, a possessed character faces its owner's camera direction, or a valid TargetLock when one is set.
- `interface` **`fort_strafeable`** (line 817) — Implemented by movement components whose ground speed depends on the angle between the movement direction and the character's facing. Applies while jogging or running; walking keeps full speed.
- `class` **`fort_swim_component`** (line 828) — Component encapsulating surface water traversal with a dedicated movement speed
- `class` **`fort_player_character`** (line 847) — The entity prefab to customize a player character
- `class` **`fort_cosmetic_component`** (line 904) — The Fortnite cosmetic component. Takes the place of cosmetic_component on an entity. Subclasses such as fort_outfit_cosmetic_component add the data for a kind of cosmetic.
- `class` **`fort_cosmetic_loadout_component`** (line 911) — Dresses the Fortnite character linked to this entity with the loadout's outfit, using the full Fortnite character customization. Players are re-dressed in place on top of their own loadout, which is left untouched. NPCs spawned by fort_npc_component are re-dressed in place, and their later spawns wear the outfit. This component requires linking to a Fortnite character.
- `class` **`fort_cosmetic_prefab`** (line 915) — The entity prefab for a Fortnite cosmetic: a cosmetic_prefab whose cosmetic component is a fort_cosmetic_component.
- `class` **`fort_outfit_cosmetic`** (line 920) — A Fortnite outfit. A fort_cosmetic_loadout_component dresses the Fortnite character linked to its entity in it. To make one, subclass it and map DefaultCosmeticStyle in Styles to a prefab made in the editor based on a body type template such as masculine_medium_outfit_template. The template the prefab is based on sets the body type.
- `class` **`creative_mannequin_outfit`** (line 924) — The Fortnite Creative mannequin outfit. To dress a Fortnite character in it, call SetCosmetic(OutfitCosmeticCategory, creative_mannequin_outfit) on the fort_cosmetic_loadout_component of the character's entity.
- `class` **`masculine_medium_outfit_template`** (line 929) — The prefab for the masculine medium body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
- `class` **`feminine_medium_outfit_template`** (line 934) — The prefab for the feminine medium body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
- `class` **`masculine_large_outfit_template`** (line 939) — The prefab for the masculine large body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
- `class` **`feminine_large_outfit_template`** (line 944) — The prefab for the feminine large body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
- `class` **`fort_outfit_cosmetic_component`** (line 949) — The Fortnite cosmetic component of an outfit. Also stores the outfit's face for native code.
- `class` **`fort_outfit_cosmetic_prefab`** (line 953) — The entity prefab for a Fortnite outfit: a fort_cosmetic_prefab whose cosmetic component is a fort_outfit_cosmetic_component.
- `class` **`boar_mesh_component`** (line 963)
- `class` **`boar_cosmetic`** (line 969)
- `class` **`boar_template`** (line 974)
- `class` **`chicken_mesh_component`** (line 978)
- `class` **`chicken_cosmetic`** (line 984)
- `class` **`chicken_template`** (line 989)
- `class` **`guard_template`** (line 995) — The entity prefab for a creator customizable guard
- `class` **`raptor_mesh_component`** (line 999)
- `class` **`raptor_cosmetic`** (line 1008)
- `class` **`raptor_template`** (line 1013)
- `class` **`wolf_mesh_component`** (line 1017)
- `class` **`wolf_cosmetic`** (line 1023)
- `class` **`wolf_template`** (line 1028)
- `interface` **`fort_character`** (line 1034) — Main API implemented by Fortnite characters.
- `struct` **`stasis_args`** (line 1146) — Parameters for `fort_character.PutInStasis` function.

## Verse Digest Definition

```verse
Characters<public> := module:
    # Verse path: /Fortnite.com/Characters
    using {/UnrealEngine.com}
    using {/Verse.org/Presentation}
    using {/Verse.org/Native}
    using {/Verse.org/Simulation}
    using {/Verse.org/SceneGraph}
    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating an amplified launch impulse when jumping from a ledge while sprinting
    fort_boosted_jump_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Vertical jump velocity during a boosted jump, in cm/s.
        var<private> VerticalVelocity<native><public>:float = external {}

        SetVerticalVelocity<native><public>(NewVerticalVelocity:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Horizontal velocity the character is instantly boosted to when performing a boosted jump, in cm/s.
        var<private> HorizontalVelocity<native><public>:float = external {}

        SetHorizontalVelocity<native><public>(NewHorizontalVelocity:float)<transacts>:void

        BoostedJumpEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating crouch settings to drive Fortnite crouched movement
    fort_crouch_component<native><public> := class<final_super><epic_internal>(component, enableable, fort_strafeable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while walking crouched, in cm/s.
        var<private> CrouchWalkSpeed<native><public>:float = external {}

        SetCrouchWalkSpeed<native><public>(NewCrouchWalkSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while jogging crouched, in cm/s. The character is always running when moving forward, so this applies when it isn't, such as backward.
        var<private> CrouchJogSpeed<native><public>:float = external {}

        SetCrouchJogSpeed<native><public>(NewCrouchJogSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while running crouched, in cm/s. By default, the character is always considered to be running when moving forward, so this is the forward crouched speed.
        var<private> CrouchRunSpeed<native><public>:float = external {}

        SetCrouchRunSpeed<native><public>(NewCrouchRunSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {1.000000}}
        # Ground speed multiplier, from 0.0 to 1.0, while moving sideways crouched.
        var SidewaysSpeedModifier<override><native>:float = external {}

        SetSidewaysSpeedModifier<native><override>(NewSidewaysSpeedModifier:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {1.000000}}
        # Ground speed multiplier, from 0.0 to 1.0, while moving backwards crouched.
        var BackwardSpeedModifier<override><native>:float = external {}

        SetBackwardSpeedModifier<native><override>(NewBackwardSpeedModifier:float)<transacts>:void

        EnterCrouchEvent<native><public>:listenable(entity) = external {}

        ExitCrouchEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating Down But Not Out settings for a Fortnite character
    fort_down_but_not_out_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum movement speed while in the downed state, in cm/s.
        var<private> MaxSpeed<native><public>:float = external {}

        SetMaxSpeed<native><public>(NewMaxSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100.000000}}
        # Percentage of maximum health restored by a successful revive.
        var<private> PercentageHealthAfterRevive<native><public>:float = external {}

        SetPercentageHealthAfterRevive<native><public>(NewPercentageHealthAfterRevive:float)<transacts>:void

        @editable {}
        # Whether the character can be revived by interaction while downed.
        var<private> Revivable<native><public>:logic = external {}

        SetRevivable<native><public>(NewRevivable:logic)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {3600.000000}}
        # Seconds a reviver must hold the revive interaction to complete it.
        var<private> TimeToRevive<native><public>:float = external {}

        SetTimeToRevive<native><public>(NewTimeToRevive:float)<transacts>:void

        EnterDBNOEvent<native><public>:listenable(entity) = external {}

        ExitDBNOEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating a deployable glider providing steerable, speed-limited descent
    fort_glide_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100.000000}}
        # Horizontal friction applied while gliding, damping lateral drift.
        var<private> LateralFriction<native><public>:float = external {}

        SetLateralFriction<native><public>(NewLateralFriction:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum horizontal speed while gliding, in cm/s.
        var<private> MaxLateralSpeed<native><public>:float = external {}

        SetMaxLateralSpeed<native><public>(NewMaxLateralSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum downward speed while gliding, in cm/s.
        var<private> TerminalVelocity<native><public>:float = external {}

        SetTerminalVelocity<native><public>(NewTerminalVelocity:float)<transacts>:void

        @editable {}
        # If true, the glider can be redeployed mid-air when the character is at a sufficient height.
        var<private> GliderRedeploy<native><public>:logic = external {}

        SetGliderRedeploy<native><public>(NewGliderRedeploy:logic)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100000.000000}}
        # Minimum height above the ground at which the glider can be deployed, in cm.
        var<private> MinimumDeployHeight<native><public>:float = external {}

        SetMinimumDeployHeight<native><public>(NewMinimumDeployHeight:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100000.000000}}
        # Height above the ground at which the glider deploys automatically, in cm.
        var<private> AutoDeployHeight<native><public>:float = external {}

        SetAutoDeployHeight<native><public>(NewAutoDeployHeight:float)<transacts>:void

        EnterGlideEvent<native><public>:listenable(entity) = external {}

        ExitGlideEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating traversal over low obstacles at full forward speed
    fort_hurdle_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable {}
        # Whether the character automatically hurdles.
        var<private> AutoHurdle<native><public>:logic = external {}

        SetAutoHurdle<native><public>(NewAutoHurdle:logic)<transacts>:void

        @editable {}
        # Whether the character can hurdle over low obstacles when they can be jumped over.
        var<private> HurdleOverJumpableObjects<native><public>:logic = external {}

        SetHurdleOverJumpableObjects<native><public>(NewHurdleOverJumpableObjects:logic)<transacts>:void

        HurdleEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating jumping settings to drive Fortnite movement settings
    fort_jump_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Initial vertical velocity applied when the pawn jumps, in cm/s.
        var<private> JumpVelocity<native><public>:float = external {}

        SetJumpVelocity<native><public>(NewJumpVelocity:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {3600.000000}}
        # The max time between jumps, sequencing through values in the JumpChainVelocityScalars.
        var<private> JumpChainInterval<native><public>:float = external {}

        SetJumpChainInterval<native><public>(NewJumpChainInterval:float)<transacts>:void

        @editable
        # Penalty applied to the `JumpVelocity` when jumping in quick succession. Index 0 is the first jump.
        var<private> JumpChainVelocityScalars<native><public>:[]float = external {}

        SetJumpChainVelocityScalars<native><public>(NewJumpChainVelocityScalars:[]float)<transacts>:void

        JumpEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating base movement capability: ground speeds and airborne directional control
    fort_locomotion_component<native><public> := class<final_super><epic_internal>(component, fort_strafeable, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Minimum movement speed (cm/s) the character can move. Clamps at 0.0.
        var<private> WalkSpeed<native><public>:float = external {}

        SetWalkSpeed<native><public>(NewWalkSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while jogging, in cm/s. The character is always running when moving forward, so this applies when it isn't, such as backward.
        var<private> JogSpeed<native><public>:float = external {}

        SetJogSpeed<native><public>(NewJogSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while running, in cm/s. By default, the character is always considered to be running when moving forward, so this is the forward speed.
        var<private> RunSpeed<native><public>:float = external {}

        SetRunSpeed<native><public>(NewRunSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100000.000000}}
        # Sets the maximum acceleration, which is the rate of change of velocity.
        var<private> Acceleration<native><public>:float = external {}

        SetAcceleration<native><public>(NewAcceleration:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {1.000000}}
        # Degree of horizontal control, from 0.0 to 1.0, the character has while airborne.
        var<private> AirControl<native><public>:float = external {}

        SetAirControl<native><public>(NewAirControl:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {1.000000}}
        # Ground speed multiplier, from 0.0 to 1.0, while moving sideways.
        var SidewaysSpeedModifier<override><native>:float = external {}

        SetSidewaysSpeedModifier<native><override>(NewSidewaysSpeedModifier:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {1.000000}}
        # Ground speed multiplier, from 0.0 to 1.0, while moving backwards.
        var BackwardSpeedModifier<override><native>:float = external {}

        SetBackwardSpeedModifier<native><override>(NewBackwardSpeedModifier:float)<transacts>:void

        EnterInAirEvent<native><public>:listenable(entity) = external {}

        ExitInAirEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating traversal onto ledges above hurdle height
    fort_mantle_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Minimum ledge height the character can mantle onto, in cm.
        var<private> MinLedgeHeight<native><public>:float = external {}

        SetMinLedgeHeight<native><public>(NewMinLedgeHeight:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Minimum ledge height the character can mantle onto while in water, in cm.
        var<private> MinLedgeHeightInWater<native><public>:float = external {}

        SetMinLedgeHeightInWater<native><public>(NewMinLedgeHeightInWater:float)<transacts>:void

        MantleEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating free-fall descent with lateral steering and a capped fall speed
    fort_skydive_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100000.000000}}
        # Maximum acceleration achievable while skydiving, in cm/s^2.
        var<private> MaxAcceleration<native><public>:float = external {}

        SetMaxAcceleration<native><public>(NewMaxAcceleration:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100.000000}}
        # Horizontal friction applied while diving, damping lateral drift.
        var<private> DivingLateralFriction<native><public>:float = external {}

        SetDivingLateralFriction<native><public>(NewDivingLateralFriction:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum horizontal speed while diving, in cm/s.
        var<private> DivingMaxLateralSpeed<native><public>:float = external {}

        SetDivingMaxLateralSpeed<native><public>(NewDivingMaxLateralSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum downward speed while diving straight down, in cm/s. Blended with FreeFallTerminalVelocity by dive angle.
        var<private> DivingTerminalVelocity<native><public>:float = external {}

        SetDivingTerminalVelocity<native><public>(NewDivingTerminalVelocity:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100.000000}}
        # Horizontal friction applied while free falling without diving, damping lateral drift.
        var<private> FreeFallLateralFriction<native><public>:float = external {}

        SetFreeFallLateralFriction<native><public>(NewFreeFallLateralFriction:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum horizontal speed while free falling without diving, in cm/s.
        var<private> FreeFallMaxLateralSpeed<native><public>:float = external {}

        SetFreeFallMaxLateralSpeed<native><public>(NewFreeFallMaxLateralSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum downward speed while free falling without diving, in cm/s.
        var<private> FreeFallTerminalVelocity<native><public>:float = external {}

        SetFreeFallTerminalVelocity<native><public>(NewFreeFallTerminalVelocity:float)<transacts>:void

        EnterSkydiveEvent<native><public>:listenable(entity) = external {}

        ExitSkydiveEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating a momentum-preserving slide with optional slide-kick functionality
    fort_slide_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum speed the character can reach while sliding, in cm/s. At or below the minimum slide speed (400 by default), the character cannot slide.
        var<private> MaxSlideSpeed<native><public>:float = external {}

        SetMaxSlideSpeed<native><public>(NewMaxSlideSpeed:float)<transacts>:void

        @editable {}
        # If true, the character's slide impacts enemies, performing Slide Kick damage.
        var<private> SlideKick<native><public>:logic = external {}

        SetSlideKick<native><public>(NewSlideKick:logic)<transacts>:void

        EnterSlideEvent<native><public>:listenable(entity) = external {}

        ExitSlideEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating sprint settings to drive Fortnite sprinting movement
    fort_sprint_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Ground speed while sprinting, in cm/s.
        var<private> SprintSpeed<native><public>:float = external {}

        SetSprintSpeed<native><public>(NewSprintSpeed:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {100000.000000}}
        # Sets the maximum acceleration, which is the rate of change of velocity.
        var<private> SprintAcceleration<native><public>:float = external {}

        SetSprintAcceleration<native><public>(NewAcceleration:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Energy consumption per second, when actively Sprinting.
        var<private> SprintEnergyCost<native><public>:float = external {}

        SetSprintEnergyCost<native><public>(NewSprintEnergyCost:float)<transacts>:void

        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Energy consumed each time the character jumps while sprinting.
        var<private> SprintJumpEnergyCost<native><public>:float = external {}

        SetSprintJumpEnergyCost<native><public>(NewSprintJumpEnergyCost:float)<transacts>:void

        @editable {}
        # Determines if a character can shoulder bash through closed doors while sprinting.
        var<private> ShoulderBash<native><public>:logic = external {}

        SetShoulderBash<native><public>(NewShoulderBash:logic)<transacts>:void

        EnterSprintEvent<native><public>:listenable(entity) = external {}

        ExitSprintEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4400}
    # Without this component, characters rotate toward their movement direction. When enabled, a possessed character faces its owner's camera direction, or a valid TargetLock when one is set.
    fort_strafe_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable
        # When set to an entity with a transform_component, faces that entity while strafing. Otherwise, uses the owner's camera direction if possessed.
        var<private> TargetLock<native><public>:?entity = external {}

        SetTargetLock<native><public>(NewTargetLock:?entity)<transacts>:void

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Implemented by movement components whose ground speed depends on the angle between the movement direction and the character's facing. Applies while jogging or running; walking keeps full speed.
    fort_strafeable<native><public> := interface<epic_internal>:
        var<private> SidewaysSpeedModifier<public>:float

        SetSidewaysSpeedModifier<public>(NewSidewaysSpeedModifier:float)<transacts>:void

        var<private> BackwardSpeedModifier<public>:float

        SetBackwardSpeedModifier<public>(NewBackwardSpeedModifier:float)<transacts>:void

    @available {MinUploadedAtFNVersion := 4300}
    # Component encapsulating surface water traversal with a dedicated movement speed
    fort_swim_component<native><public> := class<final_super><epic_internal>(component, enableable):
        @editable_number(float) {MinValue := option {0.000000}; MaxValue := option {10000.000000}}
        # Maximum speed while swimming, in cm/s.
        var<private> SwimSpeed<native><public>:float = external {}

        SetSwimSpeed<native><public>(NewSwimSpeed:float)<transacts>:void

        EnterSwimEvent<native><public>:listenable(entity) = external {}

        ExitSwimEvent<native><public>:listenable(entity) = external {}

        Enable<native><override>():void

        Disable<native><override>():void

        IsEnabled<native><override>()<transacts><decides>:void

    @available {MinUploadedAtFNVersion := 4300}
    # The entity prefab to customize a player character
    fort_player_character<native><public> := class<concrete>(entity):
        # Provides the icon representing this character in developer-facing UI.
        IconComponent<native><public>:icon_component = external {}

        # Provides the name and descriptions representing this character in developer-facing UI.
        DescriptionComponent<native><public>:description_component = external {}

        # Enables possession and control of this character.
        PossessableComponent<native><public>:possessable_component = external {}

        # Core locomotion for the character, which includes ground movement and falling.
        LocomotionComponent<native><public>:fort_locomotion_component = external {}

        # Grants the character the ability to traverse water at the surface.
        SwimComponent<native><public>:fort_swim_component = external {}

        # Grants a vertical launch.
        JumpComponent<native><public>:fort_jump_component = external {}

        # Grants Sprint: a raised movement speed sustained by energy.
        SprintComponent<native><public>:fort_sprint_component = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # Faces the owner's camera direction, or a target when locked. Remove to face the movement direction.
        StrafeComponent<native><public>:fort_strafe_component = external {}

        # Grants a crouched stance with a reduced movement speed and collision profile.
        CrouchComponent<native><public>:fort_crouch_component = external {}

        # Grants a momentum-preserving slide out of a run.
        SlideComponent<native><public>:fort_slide_component = external {}

        # Grants an amplified vertical and horizontal launch when jumping from a ledge while sprinting.
        BoostedJumpComponent<native><public>:fort_boosted_jump_component = external {}

        # Grants traversal over low obstacles without loss of forward speed.
        HurdleComponent<native><public>:fort_hurdle_component = external {}

        # Grants traversal onto ledges above hurdle height.
        MantleComponent<native><public>:fort_mantle_component = external {}

        # Grants a deployable glider providing steerable, speed-limited descent.
        GlideComponent<native><public>:fort_glide_component = external {}

        # Grants controlled free-fall.
        SkydiveComponent<native><public>:fort_skydive_component = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # Grants a downed state in place of elimination, providing reduced-speed crawling and a revive window for teammates.
        DownButNotOutComponent<native><public>:fort_down_but_not_out_component = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # Holds the cosmetics applied to the character, one per cosmetic category. Without a cosmetic, the character keeps the player's own look.
        CosmeticLoadoutComponent<native><public>:(/UnrealEngine.com:)Characters.Cosmetics.cosmetic_loadout_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The Fortnite cosmetic component. Takes the place of cosmetic_component on an entity. Subclasses such as fort_outfit_cosmetic_component add the data for a kind of cosmetic.
    fort_cosmetic_component<native><public> := class<epic_internal>((/UnrealEngine.com:)Characters.Cosmetics.cosmetic_component):

    @available {MinUploadedAtFNVersion := 4400}
    # Dresses the Fortnite character linked to this entity with the loadout's outfit, using the full Fortnite character customization.
    # Players are re-dressed in place on top of their own loadout, which is left untouched.
    # NPCs spawned by fort_npc_component are re-dressed in place, and their later spawns wear the outfit.
    # This component requires linking to a Fortnite character.
    fort_cosmetic_loadout_component<native><public> := class<final><epic_internal>((/UnrealEngine.com:)Characters.Cosmetics.cosmetic_loadout_component):

    @available {MinUploadedAtFNVersion := 4400}
    # The entity prefab for a Fortnite cosmetic: a cosmetic_prefab whose cosmetic component is a fort_cosmetic_component.
    fort_cosmetic_prefab<native><public> := class<concrete><epic_internal>((/UnrealEngine.com:)Characters.Cosmetics.cosmetic_prefab):
        CosmeticComponent<override>:fort_cosmetic_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # A Fortnite outfit. A fort_cosmetic_loadout_component dresses the Fortnite character linked to its entity in it. To make one, subclass it and map DefaultCosmeticStyle in Styles to a prefab made in the editor based on a body type template such as masculine_medium_outfit_template. The template the prefab is based on sets the body type.
    fort_outfit_cosmetic<native><public> := class<abstract>((/UnrealEngine.com:)Characters.Cosmetics.cosmetic):

    @available {MinUploadedAtFNVersion := 4400}
    # The Fortnite Creative mannequin outfit. To dress a Fortnite character in it, call SetCosmetic(OutfitCosmeticCategory, creative_mannequin_outfit) on the fort_cosmetic_loadout_component of the character's entity.
    creative_mannequin_outfit<public> := class<concrete><final>(fort_outfit_cosmetic):
        Styles<override>:[(/UnrealEngine.com:)Characters.Cosmetics.cosmetic_style]castable_concrete_subtype((/UnrealEngine.com:)Characters.Cosmetics.cosmetic_prefab) = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The prefab for the masculine medium body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
    masculine_medium_outfit_template<public> := class<concrete>(fort_outfit_cosmetic_prefab):
        DescriptionComponent<override>:description_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The prefab for the feminine medium body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
    feminine_medium_outfit_template<public> := class<concrete>(fort_outfit_cosmetic_prefab):
        DescriptionComponent<override>:description_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The prefab for the masculine large body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
    masculine_large_outfit_template<public> := class<concrete>(fort_outfit_cosmetic_prefab):
        DescriptionComponent<override>:description_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The prefab for the feminine large body type. To make an outfit with this body type, make a prefab in the editor based on it, remove its existing mesh component (a placeholder cube), add a mesh component with your mesh, then subclass fort_outfit_cosmetic in Verse and map DefaultCosmeticStyle to your prefab in Styles. An entity has only one component of each type, so the placeholder has to be removed before the new mesh component is added.
    feminine_large_outfit_template<public> := class<concrete>(fort_outfit_cosmetic_prefab):
        DescriptionComponent<override>:description_component = external {}

    @available {MinUploadedAtFNVersion := 4400}
    # The Fortnite cosmetic component of an outfit. Also stores the outfit's face for native code.
    fort_outfit_cosmetic_component<native><public> := class<final><epic_internal>(fort_cosmetic_component):

    @available {MinUploadedAtFNVersion := 4400}
    # The entity prefab for a Fortnite outfit: a fort_cosmetic_prefab whose cosmetic component is a fort_outfit_cosmetic_component.
    fort_outfit_cosmetic_prefab<native><public> := class<concrete><epic_internal>(fort_cosmetic_prefab):
        MeshComponent<native><public>:mesh_component = external {}

        CosmeticComponent<override>:fort_outfit_cosmetic_component = external {}

    # Verse path: /Fortnite.com/Characters
    using {/Verse.org/Diagnostics}
    using {/Verse.org/Assets}
    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    boar_mesh_component<public> := class<final><epic_internal>(mesh_component):
        @editable
        var Boar<public>:material = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    boar_cosmetic<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @export_metadata {Category := "NavigationRequirements"; Key := "Phoebe"; Value := ""}
    @experimental
    boar_template<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    chicken_mesh_component<public> := class<final><epic_internal>(mesh_component):
        @editable
        var Chicken<public>:material = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    chicken_cosmetic<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @export_metadata {Category := "NavigationRequirements"; Key := "Phoebe"; Value := ""}
    @experimental
    chicken_template<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4400}
    @export_metadata {Category := "NavigationRequirements"; Key := "Phoebe"; Value := ""}
    @experimental
    # The entity prefab for a creator customizable guard
    guard_template<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    raptor_mesh_component<public> := class<final><epic_internal>(mesh_component):
        @editable
        var ML_JungleRaptor_Dinosaur<public>:material = external {}

        @editable
        var ML_JungleRaptor_Dinosaur_eye<public>:material = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    raptor_cosmetic<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @export_metadata {Category := "NavigationRequirements"; Key := "Phoebe"; Value := ""}
    @experimental
    raptor_template<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    wolf_mesh_component<public> := class<final><epic_internal>(mesh_component):
        @editable
        var Wolf<public>:material = external {}

    @available {MinUploadedAtFNVersion := 4300}
    @experimental
    wolf_cosmetic<public> := class<concrete>(entity):

    @available {MinUploadedAtFNVersion := 4300}
    @export_metadata {Category := "NavigationRequirements"; Key := "Phoebe"; Value := ""}
    @experimental
    wolf_template<public> := class<concrete>(entity):

    using {/Verse.org/SpatialMath}
    using {/UnrealEngine.com/Temporary/SpatialMath}
    using {/Fortnite.com/Game}
    # Main API implemented by Fortnite characters.
    fort_character<native><public> := interface<unique><epic_internal>(positional, healable, healthful, damageable, shieldable, game_action_instigator, game_action_causer):
        # Returns the agent associated with this `fort_character`. Use this when interacting with APIs that require an `agent` reference.
        GetAgent<public>()<transacts><decides>:agent

        # Signaled when this `fort_character` is eliminated from the match.
        EliminatedEvent<public>():listenable(elimination_result)

        # Returns the rotation where this `fort_character` is looking or aiming at.
        GetViewRotation<public>()<transacts>:(/UnrealEngine.com/Temporary/SpatialMath:)rotation

        # Returns the location where this `fort_character` is looking or aiming from.
        GetViewLocation<public>()<transacts>:(/UnrealEngine.com/Temporary/SpatialMath:)vector3

        @available {MinUploadedAtFNVersion := 4400}
        # Returns the transform this `fort_character` is looking or aiming from, with identity scale.
        GetGlobalViewTransform<public>()<transacts>:(/Verse.org/SpatialMath:)transform

        # Signaled when this `fort_character` jumps. Returns a listenable with a payload of this `fort_character`.
        JumpedEvent<public>():listenable(fort_character)

        # Signaled when this `fort_character` changes crouch state.
        # Sends `tuple` payload:
        #  - 0: the `fort_character` that changed crouch states.
        #  - 1: `true` if the character is crouching. `false` if the character is not crouching.
        CrouchedEvent<public>():listenable(tuple(fort_character, logic))

        # Signaled when this `fort_character` changes sprint state.
        # Sends `tuple` payload:
        #  - 0: the `fort_character` that changed sprint state.
        #  - 1: `true` if the character is sprinting. `false` if the character stopped sprinting.
        SprintedEvent<public>():listenable(tuple(fort_character, logic))

        # Succeeds if this `fort_character` is in the world and has not been eliminated. Most fort_character actions will silently fail if this fails. Please test IsActive if you want to handle these failure cases rather than allow them to silently fail.
        IsActive<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is in the 'Down But Not Out' state. In this state the character is down but can still be revived by teammates for a period of time.
        IsDownButNotOut<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is crouching.
        IsCrouching<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is standing on the ground.
        IsOnGround<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is standing in the air.
        IsInAir<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is inside water volume.
        IsInWater<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is in falling locomotion state.
        IsFalling<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is in gliding locomotion state.
        IsGliding<public>()<transacts><decides>:void

        # Succeeds if this `fort_character` is in flying locomotion state.
        IsFlying<public>()<transacts><decides>:void

        # Puts this `fort_character` into stasis, preventing certain types of movement specified by `Args`.
        PutInStasis<public>(Args:stasis_args)<transacts>:void

        # Release this `fort_character` from stasis.
        ReleaseFromStasis<public>()<transacts>:void

        # Sets this `fort_character` visibility to visible.
        Show<public>():void

        # Sets this `fort_character` visibility to invisible.
        Hide<public>():void

        # Control if this `fort_character` can be damaged.
        SetVulnerability<public>(Vulnerable:logic)<transacts>:void

        # Succeeds if this `fort_character` can be damaged. Fails if this `fort_character` cannot be damaged.
        IsVulnerable<public>()<transacts><decides>:void

        # Teleports this `fort_character` to the provided `Position` and applies the yaw and pitch of `Rotation`. Will fail if the `Position` specified is e.g. outside of the playspace or specifies a place where the character cannot fit.
        TeleportTo<public>(Position:(/UnrealEngine.com/Temporary/SpatialMath:)vector3, Rotation:(/UnrealEngine.com/Temporary/SpatialMath:)rotation)<transacts><decides>:void

        @available {MinUploadedAtFNVersion := 4400}
        # Teleports this `fort_character` to the provided `Position` and applies the yaw and pitch of `Rotation`. Will fail if the `Position` specified is e.g. outside of the playspace or specifies a place where the character cannot fit.
        TeleportTo<public>(Position:(/Verse.org/SpatialMath:)vector3, Rotation:(/Verse.org/SpatialMath:)rotation)<transacts><decides>:void

        # Returns the entity associated with this `fort_character`. Use this when interacting with APIs that require an `entity` reference.
        GetEntity<public>()<transacts><decides>:entity

        # Returns a ‘fort_character’s linear velocity in meters/second.
        GetLinearVelocity<public>()<reads>:(/Verse.org/SpatialMath:)vector3

        # Set a ‘fort_character’s linear velocity in meters/second. Will not do anything if physics is disabled.
        SetLinearVelocity<public>(LinearVelocity:(/Verse.org/SpatialMath:)vector3):void

        # Apply a linear impulse to a ‘fort_character’ with units in Newton*seconds. Will not do anything if physics is disabled.
        ApplyLinearImpulse<public>(LinearImpulse:(/Verse.org/SpatialMath:)vector3):void

        # Returns a ‘fort_character’s mass in kilograms.
        GetMass<public>()<reads>:float

        # Apply a force to a ‘fort_character’ with units in Newtons. Will not do anything if physics is disabled.
        ApplyForce<public>(Force:(/Verse.org/SpatialMath:)vector3):void

    # Returns the `fort_character` for `InAgent`. Fails if `InAgent` is not a `fort_character`.
    (InAgent:agent).GetFortCharacter<native><public>()<transacts><decides>:fort_character

    # Returns a `game_action_instigator` interface for `InAgent`.
    (InAgent:agent).GetInstigator<native><public>()<transacts>:game_action_instigator

    # Returns the `agent` for `InInstigator`. Fails if `InInstigator` is not an `agent`.
    (InInstigator:game_action_instigator).GetInstigatorAgent<native><public>()<transacts><decides>:agent

    # Parameters for `fort_character.PutInStasis` function.
    stasis_args<native><public> := struct:
        # Controls if `fort_character` can still turn while in stasis.
        AllowTurning<native><public>:logic = external {}

        # Controls if `fort_character` can still fall while in stasis.
        AllowFalling<native><public>:logic = external {}

        # Controls if `fort_character` can still perform emotes while in stasis.
        AllowEmotes<native><public>:logic = external {}
```

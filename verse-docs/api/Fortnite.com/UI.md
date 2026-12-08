# `/Fortnite.com/UI`

- **Import**: `using { /Fortnite.com/UI }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 60

## Types & Declarations

- `interface` **`has_map_member_info`** (line 2038) — Per member settings for a `map_layer`.
- `class` **`add_map_layer_error`** (line 2091) — Error returned when a layer cannot be added.
- `class` **`remove_map_layer_error`** (line 2095) — Error returned when a layer cannot be removed.
- `class` **`map_source`** (line 2099) — Base for the places a map image can come from, and the area it covers.
- `class` **`map_capture_source`** (line 2110) — Map image rendered live from the world.
- `class` **`map_texture_source`** (line 2114) — Map image taken from a texture.
- `class` **`map_material_source`** (line 2121) — Map image taken from a material.
- `enum` **`map_shape`** (line 2129) — Shape of the minimap panel.
- `enum` **`map_rotation_mode`** (line 2140) — Whether the minimap rotates with the player.
- `class` **`map_zoom`** (line 2150) — Base for the ways of expressing zoom.
- `class` **`map_zoom_fixed`** (line 2154) — Zoom by an explicit multiplier. A larger number means a higher level of zoom.
- `class` **`map_zoom_full_frame`** (line 2161) — Zoom so the entire map fits the minimap panel.
- `struct` **`map_appearance`** (line 2165) — Complete appearance of the map. The winning layer supplies all of it.
- `class` **`text_button_base`** (line 2200) — Button with text message common base class. Displays a button with a custom message string.
- `class` **`button_loud`** (line 2217) — Text button with big and loud styling applied.
- `class` **`button_regular`** (line 2220) — Text button with normal styling applied.
- `class` **`button_quiet`** (line 2223) — Text button with quiet styling applied.
- `interface` **`fort_hud_controller`** (line 2241) — A HUD controller that allows for showing and hiding of HUD elements.
- `class` **`creative_hud_identifier_all`** (line 2263)
- `class` **`creative_hud_identifier_build_menu`** (line 2265)
- `class` **`creative_hud_identifier_crafting_resources`** (line 2267)
- `class` **`creative_hud_identifier_elimination_counter`** (line 2269)
- `class` **`creative_hud_identifier_equipped_item`** (line 2271)
- `class` **`creative_hud_identifier_experience_level`** (line 2273)
- `class` **`creative_hud_identifier_experience_supercharged`** (line 2275)
- `class` **`creative_hud_identifier_experience_ui`** (line 2277)
- `class` **`creative_hud_identifier_health`** (line 2279)
- `class` **`creative_hud_identifier_health_numbers`** (line 2281)
- `class` **`creative_hud_identifier_hud_info`** (line 2283)
- `class` **`creative_hud_identifier_interaction_prompts`** (line 2285)
- `class` **`creative_hud_identifier_map_prompts`** (line 2287)
- `class` **`creative_hud_identifier_mimimap`** (line 2289)
- `class` **`creative_hud_identifier_minimap`** (line 2291)
- `class` **`creative_hud_identifier_pickup_stream`** (line 2293)
- `class` **`creative_hud_identifier_player_count`** (line 2295)
- `class` **`creative_hud_identifier_player_inventory`** (line 2297)
- `class` **`creative_hud_identifier_round_info`** (line 2299)
- `class` **`creative_hud_identifier_round_timer`** (line 2301)
- `class` **`creative_hud_identifier_shield_numbers`** (line 2303)
- `class` **`creative_hud_identifier_shileds`** (line 2305)
- `class` **`creative_hud_identifier_shields`** (line 2307)
- `class` **`creative_hud_identifier_storm_notifications`** (line 2309)
- `class` **`creative_hud_identifier_storm_timer`** (line 2311)
- `class` **`creative_hud_identifier_team_info`** (line 2313)
- `class` **`player_hud_identifier_all`** (line 2315)
- `class` **`hud_identifier_world_resource_wood`** (line 2317)
- `class` **`hud_identifier_world_resource_stone`** (line 2319)
- `class` **`hud_identifier_world_resource_metal`** (line 2321)
- `class` **`hud_identifier_world_resource_permanite`** (line 2323)
- `class` **`hud_identifier_world_resource_gold_currency`** (line 2325)
- `class` **`hud_identifier_world_resource_ingredient`** (line 2327)
- `class` **`hud_identifier_visual_sound_effect_weapons`** (line 2329)
- `class` **`hud_identifier_visual_sound_effect_loot`** (line 2331)
- `class` **`hud_identifier_visual_sound_effect_movement`** (line 2333)
- `class` **`hud_identifier_visual_sound_effect_vehicle`** (line 2335)
- `class` **`hud_identifier_visual_sound_effect_healing`** (line 2337)
- `class` **`hud_identifier_visual_sound_effect_all`** (line 2339)
- `class` **`hud_element_identifier`** (line 2342) — Used to identify a HUD element.
- `class` **`slider_regular`** (line 2345) — Slider with a text value. Displays a slider, its progress bar and value.
- `class` **`text_block`** (line 2386) — Text block widget. Displays text to the user.

## Verse Digest Definition

```verse
UI<public> := module:
    # Verse path: /Fortnite.com/UI
    using {/Verse.org/Native}
    @available {MinUploadedAtFNVersion := 4400}
    # Module import path: /Fortnite.com/UI/Map
    Map<public> := module:
        using {/Verse.org/Assets}
        using {/Verse.org/SpatialMath}
        using {/Verse.org/SceneGraph}
        using {/Verse.org/Simulation}
        using {/Verse.org/Native}
        using {/Verse.org/AgentGroup}
        @available {MinUploadedAtFNVersion := 4400}
        # Per member settings for a `map_layer`.
        has_map_member_info<native><public> := interface(member_info_interface):
            @available {MinUploadedAtFNVersion := 4400}
            # Appearance for this member instead of the layer appearance. Unset uses the layer appearance. An appearance with a `NaN`, `Inf` or `-Inf` value, or with a zoom factor that is not greater than `0.0`, is ignored, the member gets the layer appearance.
            Appearance<public>:?map_appearance = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # A map shown to the members of a group in place of the island map: what it shows - `View`, how it looks - `Appearance` and its rank - `Priority`. Layers do not stack. Each agent sees one layer, the enabled one with the highest `Priority` whose group holds them.
        map_layer<native><public>(member_info:subtype(has_map_member_info)) := class<final><unique>(enableable):
            (/Fortnite.com/UI/Map/map_layer:)UI_Map_map_layer_Variance<private>():tuple(member_info) = external {}

            # Allows this layer to apply.
            Enable<override><native>():void

            # Stops this layer applying without unregistering it.
            Disable<override><native>():void

            # Succeeds if this layer is enabled. Fails if it is disabled.
            IsEnabled<override><native>()<transacts><decides>:void

            @available {MinUploadedAtFNVersion := 4400}
            # Who sees this map.
            Group<public>:agent_group_interface(member_info)

            @available {MinUploadedAtFNVersion := 4400}
            # The image and the area it covers. Every layer supplies one. Setting a view with a `NaN`, `Inf` or `-Inf` center component, or with a width that is `NaN`, `Inf`, `-Inf`, zero or negative, is ignored.
            var View<public>:map_source = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Appearance for the whole group. Setting an appearance with a `NaN`, `Inf` or `-Inf` opacity, walking opacity or zoom factor, or with a zoom factor that is zero or negative, is ignored.
            var Appearance<public>:map_appearance = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Highest priority wins. Between equal priorities the source that most recently became active for the agent wins: registered, enabled or holding the agent later. Map Controller devices take part in the same ordering. Setting it to `NaN`, `Inf` or `-Inf` is ignored.
            var Priority<public>:float = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Succeeds when this layer supplies the map the agent sees. Fails if another source or the island map does.
            IsActiveFor<native><public>(Agent:agent)<decides><reads>:void

        @available {MinUploadedAtFNVersion := 4400}
        # Adds a `map_layer` to the simulation entity. Registered layers are dropped when the round ends, add them again for the next round. Returns an error if the layer is already registered or the entity is not in a world.
        (Entity:entity).AddMapLayer<native><public>(Layer:map_layer(has_map_member_info)):result(void, add_map_layer_error)

        @available {MinUploadedAtFNVersion := 4400}
        # Removes a `map_layer` from the simulation entity. Returns an error if the layer is not registered.
        (Entity:entity).RemoveMapLayer<native><public>(Layer:map_layer(has_map_member_info)):result(void, remove_map_layer_error)

        @available {MinUploadedAtFNVersion := 4400}
        # Returns the registered map layers on the simulation entity. They are the live layers, only the concrete `member_info` is erased.
        (Entity:entity).GetMapLayers<native><public>()<reads>:[]map_layer(has_map_member_info)

        @available {MinUploadedAtFNVersion := 4400}
        # Error returned when a layer cannot be added.
        add_map_layer_error<public> := class<computes>:

        @available {MinUploadedAtFNVersion := 4400}
        # Error returned when a layer cannot be removed.
        remove_map_layer_error<public> := class<computes>:

        @available {MinUploadedAtFNVersion := 4400}
        # Base for the places a map image can come from, and the area it covers.
        map_source<native><public> := class<abstract><epic_internal>:
            @available {MinUploadedAtFNVersion := 4400}
            # Center of the area in world space. A view with a `NaN`, `Inf` or `-Inf` component in its center is ignored when set on a layer.
            Center<native><public>:(/Verse.org/SpatialMath:)vector3

            @available {MinUploadedAtFNVersion := 4400}
            # Length and width (in centimeters) of the square area the map covers. Must be greater than `0.0`. A view with a `NaN`, `Inf`, `-Inf`, zero or negative width is ignored when set on a layer.
            Width<native><public>:float = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # Map image rendered live from the world.
        map_capture_source<native><public> := class<final>(map_source):

        @available {MinUploadedAtFNVersion := 4400}
        # Map image taken from a texture.
        map_texture_source<native><public> := class<final>(map_source):
            @available {MinUploadedAtFNVersion := 4400}
            # Texture to show as the map.
            Image<native><public>:texture

        @available {MinUploadedAtFNVersion := 4400}
        # Map image taken from a material.
        map_material_source<native><public> := class<final>(map_source):
            @available {MinUploadedAtFNVersion := 4400}
            # Material to show as the map.
            Material<native><public>:material

        @available {MinUploadedAtFNVersion := 4400}
        @import_as("/*.Emap_shape")
        # Shape of the minimap panel.
        map_shape<native><public> := enum<open>:
            # Leaves the shape to the player setting.
            Default
            # Square panel.
            Square
            # Circular panel.
            Circular

        @available {MinUploadedAtFNVersion := 4400}
        @import_as("/*.Emap_rotation_mode")
        # Whether the minimap rotates with the player.
        map_rotation_mode<native><public> := enum<open>:
            # Leaves the rotation to the player setting.
            Default
            # The minimap rotates to match the player's facing direction.
            On
            # The minimap keeps a fixed orientation.
            Off

        @available {MinUploadedAtFNVersion := 4400}
        # Base for the ways of expressing zoom.
        map_zoom<native><public> := class<abstract><computes><epic_internal>:

        @available {MinUploadedAtFNVersion := 4400}
        # Zoom by an explicit multiplier. A larger number means a higher level of zoom.
        map_zoom_fixed<native><public> := class<concrete><computes><final>(map_zoom):
            @available {MinUploadedAtFNVersion := 4400}
            # Zoom multiplier. Must be greater than `0.0`. An appearance with a `NaN`, `Inf`, `-Inf`, zero or negative factor is ignored when set on a layer.
            Factor<native><public>:float = external {}

        @available {MinUploadedAtFNVersion := 4400}
        # Zoom so the entire map fits the minimap panel.
        map_zoom_full_frame<native><public> := class<concrete><computes><final>(map_zoom):

        @available {MinUploadedAtFNVersion := 4400}
        # Complete appearance of the map. The winning layer supplies all of it.
        map_appearance<native><public> := struct<concrete><computes>:
            @available {MinUploadedAtFNVersion := 4400}
            # How zoomed in the minimap is.
            Zoom<native><public>:map_zoom = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Shape of the minimap panel.
            Shape<native><public>:map_shape = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Whether the minimap rotates with the player.
            RotationMode<native><public>:map_rotation_mode = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Opacity of the map. The valid range is between `0.0` and `1.0`, other values are clamped. An appearance with a `NaN`, `Inf` or `-Inf` opacity is ignored when set on a layer.
            Opacity<native><public>:float = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Whether the game info panel on the full screen map is shown.
            ShowInfoPanel<native><public>:logic = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Opacity of the map while the character is moving. The valid range is between `0.0` and `1.0`, other values are clamped. An appearance with a `NaN`, `Inf` or `-Inf` walking opacity is ignored when set on a layer. Unset keeps the default opacity.
            WalkingOpacity<native><public>:?float = external {}

            @available {MinUploadedAtFNVersion := 4400}
            # Material masking the map image. Unset applies no mask. The live capture ignores it.
            MaskedMaterial<native><public>:?material = external {}

    using {/Verse.org/Colors}
    using {/Fortnite.com/Playspaces}
    using {/Verse.org/Simulation}
    using {/Verse.org/Assets}
    using {/UnrealEngine.com/Temporary/UI}
    # Button with text message common base class. Displays a button with a custom message string.
    text_button_base<native><public> := class<abstract><epic_internal>(widget):
        # The text to display to the user. Used only during initialization of the widget and not modified by SetText.
        DefaultText<localizes><native><public>:message = external {}

        # Subscribable event that fires when the button is clicked.
        OnClick<public>():listenable(widget_message) = external {}

        # Sets the text displayed in the widget.
        SetText<native><public>(InText:message):void

        # Gets the text currently in the widget.
        GetText<native><public>():string

        # The UI input action that will trigger the Click event of this button.
        var TriggeringInputAction<public>:?input_action(logic) = external {}

    # Text button with big and loud styling applied.
    button_loud<native><public> := class<final>(text_button_base):

    # Text button with normal styling applied.
    button_regular<native><public> := class<final>(text_button_base):

    # Text button with quiet styling applied.
    button_quiet<native><public> := class<final>(text_button_base):

    @deprecated {Message := "Use `fort_playspace.GetHUDController().ShowElements()` instead."}
    # Deprecated. This function affects all players. Please use `fort_playspace.GetHUDController().ShowElements()`.
    # Shows a set of HUD elements.
    (PlayerUI:player_ui).ShowHUDElements<native><public>(HUDElements:[]hud_element_identifier):void

    @deprecated {Message := "Use `fort_playspace.GetHUDController().HideElements()` instead."}
    # Deprecated. This function affects all players. Please use `fort_playspace.GetHUDController().HideElements()`.
    # Hides a set of HUD elements.
    (PlayerUI:player_ui).HideHUDElements<native><public>(HUDElements:[]hud_element_identifier):void

    @deprecated {Message := "Use `fort_playspace.GetHUDController().ResetElementVisibility()` instead."}
    # Deprecated. This function affects all players. Please use `fort_playspace.GetHUDController().ResetElementVisibility()`.
    # Resets the visibility for a set of HUD elements.
    (PlayerUI:player_ui).ResetHUDElementVisibility<native><public>(HUDElements:[]hud_element_identifier):void

    # A HUD controller that allows for showing and hiding of HUD elements.
    fort_hud_controller<native><public> := interface<epic_internal>:
        # Shows a set of HUD elements for every player. Note: This can be overridden by rules set by 'ForPlayer' functions since player specific rules are prioritized over general rules.
        ShowElements<public>(HUDElements:[]hud_element_identifier):void

        # Hides a set of HUD elements for every player. Note: This can be overridden by rules set by 'ForPlayer' functions since player specific rules are prioritized over general rules.
        HideElements<public>(HUDElements:[]hud_element_identifier):void

        # Resets the visibility for a set of HUD elements for every player. Note: This will not clear player specific rules set by the 'ForPlayer' functions which can only be reset by calling 'ResetElementsForPlayer'.
        ResetElementVisibility<public>(HUDElements:[]hud_element_identifier):void

        # Shows a set of HUD elements for a single player. Note: This overrides general rules set by non-player functions for the given elements. Call 'ResetElementsForPlayer' in order to return the player to general behavior
        ShowElementsForPlayer<public>(Player:player, HUDElements:[]hud_element_identifier):void

        # Hides a set of HUD elements for a single player. Note: This overrides general rules set by non-player functions for the given elements. Call 'ResetElementsForPlayer' in order to return the player to general behavior
        HideElementsForPlayer<public>(Player:player, HUDElements:[]hud_element_identifier):void

        # Resets the player-specific visibility rules of a set of HUD elements for a single player. Note: This will not reset rules that have been set by means other than the 'PerPlayer' functions.
        ResetElementsForPlayer<public>(Player:player, HUDElements:[]hud_element_identifier):void

    # Get the `fort_hud_controller` for the current `fort_playspace`.
    (Playspace:fort_playspace).GetHUDController<native><public>():fort_hud_controller

    creative_hud_identifier_all<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_build_menu<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_crafting_resources<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_elimination_counter<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_equipped_item<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_experience_level<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_experience_supercharged<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_experience_ui<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_health<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_health_numbers<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_hud_info<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_interaction_prompts<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_map_prompts<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_mimimap<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_minimap<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_pickup_stream<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_player_count<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_player_inventory<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_round_info<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_round_timer<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_shield_numbers<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_shileds<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_shields<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_storm_notifications<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_storm_timer<public> := class<final>(hud_element_identifier):

    creative_hud_identifier_team_info<public> := class<final>(hud_element_identifier):

    player_hud_identifier_all<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_wood<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_stone<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_metal<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_permanite<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_gold_currency<public> := class<final>(hud_element_identifier):

    hud_identifier_world_resource_ingredient<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_weapons<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_loot<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_movement<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_vehicle<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_healing<public> := class<final>(hud_element_identifier):

    hud_identifier_visual_sound_effect_all<public> := class<final>(hud_element_identifier):

    # Used to identify a HUD element.
    hud_element_identifier<native><public> := class<abstract><epic_internal>:

    # Slider with a text value. Displays a slider, its progress bar and value.
    slider_regular<native><public> := class<final>(widget):
        # The value to display to the user. Used only during initialization of the widget and not modified by SetValue.
        DefaultValue<native><public>:float = external {}

        # The minimum value that the slider can haver. Used only during initialization of the widget and not modified by SetMinValue.
        DefaultMinValue<native><public>:float = external {}

        # The maximum value that the slider can haver. Used only during initialization of the widget and not modified by SetMaxValue.
        DefaultMaxValue<native><public>:float = external {}

        # The amount to adjust the value by, when using a controller or keyboard. Used only during initialization of the widget and not modified by SetStepSize.
        DefaultStepSize<native><public>:float = external {}

        # Sets the value of the slider, will clamp the value to be within the sliders minimum and maximum value.
        SetValue<native><public>(InValue:float):void

        # Gets the value of the slider.
        GetValue<native><public>():float

        # Sets the minimum value of the slider, will enforce that the sliders maximum value is always larger than or equal to the minimum value.
        SetMinValue<native><public>(InMinValue:float):void

        # Gets the minimum value of the slider.
        GetMinValue<native><public>():float

        # Sets the maximum value of the slider, will enforce that the sliders maximum value is always larger than or equal to the minimum value.
        SetMaxValue<native><public>(InMaxValue:float):void

        # Gets the maximum value of the slider.
        GetMaxValue<native><public>():float

        # Sets the amount to adjust the value by, when using a controller or keyboard.
        SetStepSize<native><public>(InValue:float):void

        # Gets the amount to adjust the value by.
        GetStepSize<native><public>():float

        # Subscribable event that fires when the value of the slider has changed.
        OnValueChanged<public>():listenable(widget_message) = external {}

    # Text block widget. Displays text to the user.
    text_block<native><public> := class<final>(text_base):
        # The direction the shadow is cast. Used only during initialization of the widget and not modified by SetShadowOffset.
        DefaultShadowOffset<native><public>:?(/UnrealEngine.com/Temporary/UI:)vector2 = external {}

        # The color of the shadow. Used only during initialization of the widget and not modified by SetShadowColor.
        DefaultShadowColor<native><public>:color = external {}

        # The opacity of the shadow. Used only during initialization of the widget and not modified by SetShadowOpacity.
        DefaultShadowOpacity<native><public>:type {_X:float where 0.000000 <= _X, _X <= 1.000000} = external {}

        # Sets the direction the shadow is cast.
        SetShadowOffset<native><public>(InShadowOffset:?(/UnrealEngine.com/Temporary/UI:)vector2):void

        # Gets the direction the shadow is cast.
        GetShadowOffset<native><public>():?(/UnrealEngine.com/Temporary/UI:)vector2

        # Sets the color of the shadow.
        SetShadowColor<native><public>(InColor:color):void

        # Gets the color of the shadow.
        GetShadowColor<native><public>():color

        # Sets the opacity of the shadow.
        SetShadowOpacity<native><public>(InOpacity:type {_X:float where 0.000000 <= _X, _X <= 1.000000}):void

        # Gets the opacity of the shadow.
        GetShadowOpacity<native><public>():type {_X:float where 0.000000 <= _X, _X <= 1.000000}
```

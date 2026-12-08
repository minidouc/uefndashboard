# `/Verse.org/Simulation`

- **Import**: `using { /Verse.org/Simulation }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 14

## Types & Declarations

- `class` **`session`** (line 1863) — Type for which there is a single instance per round.  Use `GetSession` to get the current round's `session` instance. May be used with `weak_map` to implement global variables. Note: may be changed in a future release to a single instance per game. Round-local behavior should not be relied upon.
- `enum` **`session_environment`** (line 1870) — Specifies what type of environment the current session is in.
- `class` **`team`** (line 1890)
- `interface` **`has_tags`** (line 1897) — An interface representing a mutable collection of tags.
- `class` **`tag`** (line 1923) — A base type used for tagging objects in order to hierarchically evaluate an objects classification.
- `struct` **`tag_key`** (line 1927) — A `tag_key` is the return value from adding a `tag` to a container implementing the `has_tags` interface, and is used to selectively remove such an instance from the same container.
- `enum` **`tag_search_sort_type`** (line 1929)
- `class` **`tag_search_criteria`** (line 1935) — Advanced tag search criteria
- `interface` **`tag_view`** (line 1950) — A queryable collection of tags.
- `class` **`agent`** (line 1961)
- `class` **`player`** (line 1965)
- `class` **`editable`** (line 1974)
- `class` **`editable_text_box`** (line 1985)
- `class` **`editable_container`** (line 2088)

## Verse Digest Definition

```verse
# Verse path: /Verse.org
# Module import path: /Verse.org/Simulation
Simulation<public> := module:
    using {/Verse.org/Native}
    # Type for which there is a single instance per round.  Use `GetSession` to get the current round's `session` instance. May be used with `weak_map` to implement global variables.
    # Note: may be changed in a future release to a single instance per game. Round-local behavior should not be relied upon.
    session<native><public> := class<unique><module_scoped_var_weak_map_key><epic_internal>:

    # Returns the `session` corresponding to the current round.  The result can be used with `weak_map` to implement global variables.
    # Note: may be changed in a future release to return a single instance per game. Round-local behavior should not be relied upon.
    GetSession<native><public>()<reads>:session

    # Specifies what type of environment the current session is in.
    session_environment<native><public> := enum:
        # The current session is in an Edit environment for an experience, such as a session started within UEFN.
        Edit
        # The current session is in a Private environment for an experience, such as a playtest.
        Private
        # The current session is in a Live environment for an experience.
        Live

    @available {MinUploadedAtFNVersion := 3800}
    (Session:session).Environment<native><public>()<transacts>:session_environment

    # Waits specified number of seconds and then resumes. If `Seconds` = 0.0 then it waits until next tick/frame/update. If `Seconds` = Inf then it waits forever and only calls back if canceled - such as via `race`. If `Seconds` < 0.0 then it completes immediately and does not yield to other aysnc expressions.
    # Waiting until the next update (0.0) is especially useful in a loop of a coroutine that needs to do some work every update and this yields to other coroutines so that it doesn't hog a processor's resources.
    # Waiting forever (Inf) will have any expression that follows never be evaluated. Occasionally it is desireable to have a task never complete such as the last expression in a `race` subtask where the task must never win the race though it still may be canceled earlier.
    # Immediately completing (less than 0) is useful when you want programmatic control over whether an expression yields or not.
    Sleep<native><public>(Seconds:float)<suspends>:void

    # Get the seconds that have elapsed since the world began simulating
    GetSimulationElapsedTime<native><public>()<transacts>:float

    team<native><public> := class<unique><epic_internal>:

    # Verse path: /Verse.org/Simulation
    # Module import path: /Verse.org/Simulation/Tags
    Tags<public> := module:
        using {/Verse.org/Native}
        # An interface representing a mutable collection of tags.
        has_tags<native><public> := interface<epic_internal>:
            # Adds a `tag` instance to this container. Returns a `tag_key` that is uniquely associated with the added instance.
            AddTag<native_callable><public>(Tag:tag)<transacts>:tag_key

            # Removes the tag instance associated with the `tag_key`, succeeds if an instance was removed, fails otherwise.
            RemoveTag<native_callable><public>(Key:tag_key)<transacts><decides>:void

            # Removes all tag instances of type `tag_type`, succeeds if at least one instance was removed, fails otherwise.
            RemoveAllTags<native_callable><public>(tag_type:castable_subtype(tag))<transacts><decides>:void

            # Removes all tag instances that are not of type `tag_type`, succeeds if at least one instance was removed, fails otherwise.
            RemoveAllTagsExcept<native_callable><public>(tag_type:castable_subtype(tag))<transacts><decides>:void

            # Removes all tag instances that are not of any of the types in `tag_types`, succeeds if at least one instance was removed, fails otherwise.
            RemoveAllTagsExcept<native_callable><public>(tag_types:[]castable_subtype(tag))<transacts><decides>:void

            # Succeeds if at least one tag of type `tag_type` is found in this container, fails otherwise.
            ContainsTag<native_callable><public>(tag_type:castable_subtype(tag))<decides><reads>:void

            # Fails if at least one type in `tag_types` cannot be found in this container, succeeds otherwise. Note that this means that if `tag_types` is empty this call succeeds.
            ContainsAllTags<native_callable><public>(tag_types:[]castable_subtype(tag))<decides><reads>:void

            # Succeeds if at least of the types in `tag_types` is found in this container, fails otherwise. Note that this means that if `tag_types` is empty this call fails.
            ContainsAnyTag<native_callable><public>(tag_types:[]castable_subtype(tag))<decides><reads>:void

        # A base type used for tagging objects in order to hierarchically evaluate an objects classification.
        tag<native><public> := class<abstract><castable>:

        @import_as("/*.FVerseTagKey")
        # A `tag_key` is the return value from adding a `tag` to a container implementing the `has_tags` interface, and is used to selectively remove such an instance from the same container.
        tag_key<native><public> := struct<uht_comparable><internal>:

        tag_search_sort_type<native><public> := enum:
            Unsorted
            Sorted

        @deprecated {Message := "`tag_search_criteria` is part of the old tag API. Use `FindCreativeObjectsWithTag` with a `tag` type instead."}
        # Advanced tag search criteria
        tag_search_criteria<native><public> := class:
            # Tags required to be on the object.
            RequiredTags<native><public>:[]tag = external {}

            # Tags that are used if no required tags are specified. These are treated as if any of them will do.
            PreferredTags<native><public>:[]tag = external {}

            # Tags that may NOT be on the object. All items with these tags are excluded from the search.
            ExclusionTags<native><public>:[]tag = external {}

            # Flag to request sorting the results by tag.
            SortType<native><public>:tag_search_sort_type = external {}

        @deprecated {Message := "`tag_view` is part of the old tag API. Use the `has_tags` interface instead."}
        # A queryable collection of tags.
        tag_view<native><public> := interface<epic_internal>:
            # Determine if TagToCheck is present in this container, also checking against parent tags {"A.1"}.Has("A") will return True, {"A"}.Has("A.1") will return False If TagToCheck is not Valid it will always return False.
            Has<public>(TagToCheck:tag)<decides><reads>:void

            # Checks if this container contains ANY of the tags in the specified container, also checks against parent tags {"A.1"}.HasAny({"A","B"}) will return True, {"A"}.HasAny({"A.1","B"}) will return False If InTags is empty/invalid it will always return False.
            HasAny<public>(InTags:[]tag)<decides><reads>:void

            # Checks if this container contains ALL of the tags in the specified container, also checks against parent tags {"A.1","B.1"}.HasAll({"A","B"}) will return True, {"A","B"}.HasAll({"A.1","B.1"}) will return False If InTags is empty/invalid it will always return True, because there were no failed checks.
            HasAll<public>(InTags:[]tag)<decides><reads>:void

    using {/Verse.org/SceneGraph}
    agent<native><public> := class<unique><epic_internal>(entity):

    (/Verse.org/Simulation:)MakeLocalizableValue<epic_internal>(Agent:agent):localizable_agent = external {}

    player<native><public> := class<unique><persistent><module_scoped_var_weak_map_key><epic_internal>(agent):
        # Succeeds when this `player` may be used as a module-scoped `var` `weak_map` key. This coincides with the corresponding player having joined the game and not yet left. Using a `player` as a module-scope `var` `weak_map` key when this method fails results in a runtime error.
        IsActive<native><public>()<decides><reads>:void


    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable<public> := class<computes>(attribute):
        # The tooltip displayed in the editor.
        ToolTip<public>:message = external {}

        # The categories displayed in the editor.
        Categories<public>:[]message = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_text_box<public> := class<final><computes>(editable):
        # True if the editor text box should support multiple lines.
        MultiLine<public>:logic = external {}

        # The maximum length of the text.
        MaxLength<public>:int = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_slider<public>(t:type) := class<final><computes>(editable):
        (/Verse.org/Simulation/editable_slider:)Simulation_editable_slider_Variance<private>():tuple(t, t, t, t) = external {}

        # The minimum value of the editor slider.
        MinValue<public>:?t = external {}

        # The maximum value of the editor slider.
        MaxValue<public>:?t = external {}

        # The amount the slider moves for each step.
        SliderDelta<public>:?t = external {}

        # Used to scale a slider exponentially. Common values are found within the range of 1-20.
        SliderExponent<public>:?t = external {}

        # Used to change how sensitive the field value is when moving the slider via mouse cursor.
        MouseLinearDeltaSensitivity<public>:float = external {}

        MouseShiftMovePixelPerDelta<public>:float = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_number<public>(t:type) := class<final><computes>(editable):
        (/Verse.org/Simulation/editable_number:)Simulation_editable_number_Variance<private>():tuple(t, t, t) = external {}

        # The minimum value the editor allows.
        MinValue<public>:?t = external {}

        # The maximum value the editor allows.
        MaxValue<public>:?t = external {}

        # Snap the spinbox to the nearest delta.
        SpinBoxDelta<public>:?t = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_vector_slider<public>(t:type) := class<final><computes>(editable):
        (/Verse.org/Simulation/editable_vector_slider:)Simulation_editable_vector_slider_Variance<private>():tuple(t, t, t, t) = external {}

        # Show the button that allows locking the vector aspect ratio.
        ShowPreserveRatio<public>:logic = external {}

        # Show the button that allows normalizing the vector.
        ShowNormalize<public>:logic = external {}

        # The minimum value allowed for each vector element.
        MinComponentValue<public>:?t = external {}

        # The maximum value allowed for each vector element.
        MaxComponentValue<public>:?t = external {}

        # The amount the slider moves for each step.
        SliderDelta<public>:?t = external {}

        # Used to scale a slider exponentially. Common values are found within the range of 1-20.
        SliderExponent<public>:?t = external {}

        # Used to change how sensitive the field value is when moving the slider via mouse cursor.
        MouseLinearDeltaSensitivity<public>:float = external {}

        MouseShiftMovePixelPerDelta<public>:float = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_vector_number<public>(t:type) := class<final><computes>(editable):
        (/Verse.org/Simulation/editable_vector_number:)Simulation_editable_vector_number_Variance<private>():tuple(t, t, t) = external {}

        # Show the button that allows locking the vector aspect ratio.
        ShowPreserveRatio<public>:logic = external {}

        # Show the button that allows normalizing the vector.
        ShowNormalize<public>:logic = external {}

        # The minimum value allowed for each vector element.
        MinComponentValue<public>:?t = external {}

        # The maximum value allowed for each vector element.
        MaxComponentValue<public>:?t = external {}

        # Snap the spinbox to the nearest delta.
        SpinBoxDelta<public>:?t = external {}

    @attribscope_class
    @attribscope_struct
    @attribscope_data
    @customattribhandler
    editable_container<public> := class<final><computes>(editable):
        # If true, allows reordering of the container elements in the editor.
        AllowReordering<public>:logic = external {}
```

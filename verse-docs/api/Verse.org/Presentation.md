# `/Verse.org/Presentation`

- **Import**: `using { /Verse.org/Presentation }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 2

## Types & Declarations

- `class` **`description_component`** (line 3504) — Component that holds the details for an entity, such as name and description.
- `interface` **`has_description`** (line 3516) — Interface that provides descriptive names or text.

## Verse Digest Definition

```verse
Presentation<public> := module:
    # Verse path: /Verse.org/Presentation
    using {/Verse.org/Simulation}
    using {/Verse.org/SceneGraph}
    # Component that holds the details for an entity, such as name and description.
    description_component<native><public> := class<final_super>(component, has_description):
        var Name<override>:message = external {}

        var Description<override>:message = external {}

        var ShortDescription<override>:message = external {}

        OnBeginSimulation<override>():void = external {}

        OnEndSimulation<override>():void = external {}

    # Interface that provides descriptive names or text.
    has_description<native><public> := interface:
        @editable
        # The display name of this entity.
        var Name<public>:message

        @editable
        # The full description of this entity.
        var Description<public>:message

        @editable
        # A shortened description of this entity.
        var ShortDescription<public>:message
```

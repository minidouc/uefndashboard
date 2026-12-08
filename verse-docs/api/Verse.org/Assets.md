# `/Verse.org/Assets`

- **Import**: `using { /Verse.org/Assets }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 8

## Types & Declarations

- `class` **`animation_sequence`** (line 1827)
- `class` **`material`** (line 1830)
- `class` **`particle_system`** (line 1833)
- `class` **`mesh`** (line 1836)
- `class` **`sound_wave`** (line 1839)
- `class` **`texture`** (line 1842)
- `class` **`input_mapping`** (line 1848)
- `interface` **`has_icon`** (line 1851) — Interface that provides an icon.

## Verse Digest Definition

```verse
# Verse path: /Verse.org
# Module import path: /Verse.org/Assets
Assets<public> := module:
    using {/Verse.org/Simulation}
    @predicts_compatible
    animation_sequence<native><public> := class<computes><final><epic_internal>:

    @predicts_compatible
    material<native><public> := class<epic_internal>:

    @predicts_compatible
    particle_system<native><public> := class<computes><final><epic_internal>:

    @predicts_compatible
    mesh<native><public> := class<computes><epic_internal>:

    @predicts_compatible
    sound_wave<native><public> := class<computes><final><epic_internal>:

    @predicts_compatible
    texture<native><public> := class<computes><final><epic_internal>:

    input_action<native><public>(t:type) := class<allocates><unique><computes><epic_internal>:
        (/Verse.org/Assets/input_action:)Assets_input_action_Variance<private>():tuple(t) = external {}

    @predicts_compatible
    input_mapping<native><public> := class<computes><epic_internal>:

    # Interface that provides an icon.
    has_icon<native><public> := interface:
        @editable
        # A texture used as the 2D visual representation of this entity (e.g. an icon or portrait).
        var Icon<public>:texture
```

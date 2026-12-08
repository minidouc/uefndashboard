# `/Fortnite.com/FortHealthPipeline`

- **Import**: `using { /Fortnite.com/FortHealthPipeline }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 6

## Types & Declarations

- `class` **`fort_overshield_tag`** (line 62) — Identity tag for the Fortnite Overshield health pool.
- `class` **`fort_shield_tag`** (line 66) — Identity tag for the Fortnite Shield health pool.
- `class` **`fort_health_tag`** (line 70) — Identity tag for the Fortnite Health health pool.
- `class` **`fort_overshield`** (line 74) — The Fortnite Overshield health pool; identity is fixed to fort_overshield_tag.
- `class` **`fort_shield`** (line 79) — The Fortnite Shield health pool; identity is fixed to fort_shield_tag.
- `class` **`fort_health`** (line 84) — The Fortnite Health health pool; identity is fixed to fort_health_tag.

## Verse Digest Definition

```verse
# Verse path: /Fortnite.com
# Module import path: /Fortnite.com/FortHealthPipeline
FortHealthPipeline<public> := module:
    using {/Verse.org/Native}
    using {/UnrealEngine.com/HealthPipeline}
    @available {MinUploadedAtFNVersion := 4300}
    # Identity tag for the Fortnite Overshield health pool.
    fort_overshield_tag<native><public> := class<final>(health_pool_tag):

    @available {MinUploadedAtFNVersion := 4300}
    # Identity tag for the Fortnite Shield health pool.
    fort_shield_tag<native><public> := class<final>(health_pool_tag):

    @available {MinUploadedAtFNVersion := 4300}
    # Identity tag for the Fortnite Health health pool.
    fort_health_tag<native><public> := class<final>(health_pool_tag):

    @available {MinUploadedAtFNVersion := 4300}
    # The Fortnite Overshield health pool; identity is fixed to fort_overshield_tag.
    fort_overshield<native><public> := class<concrete><final>(health_pool_entry):
        Tag<override>:health_pool_tag = external {}

    @available {MinUploadedAtFNVersion := 4300}
    # The Fortnite Shield health pool; identity is fixed to fort_shield_tag.
    fort_shield<native><public> := class<concrete><final>(health_pool_entry):
        Tag<override>:health_pool_tag = external {}

    @available {MinUploadedAtFNVersion := 4300}
    # The Fortnite Health health pool; identity is fixed to fort_health_tag.
    fort_health<native><public> := class<concrete><final>(health_pool_entry):
        Tag<override>:health_pool_tag = external {}
```

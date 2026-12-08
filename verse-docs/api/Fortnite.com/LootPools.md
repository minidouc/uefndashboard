# `/Fortnite.com/LootPools`

- **Import**: `using { /Fortnite.com/LootPools }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 6

## Types & Declarations

- `class` **`fort_loot_pool_chest`** (line 13063) — Rolls the loot of a regular Fortnite chest.
- `class` **`fort_loot_pool_chest_rare`** (line 13068) — Rolls the loot of a rare Fortnite chest, the upgraded version a regular chest can spawn as.
- `class` **`fort_loot_pool_ammo_box`** (line 13073) — Rolls the loot of a Fortnite ammo box.
- `class` **`fort_loot_pool_ammo_box_rare`** (line 13078) — Rolls the loot of a rare Fortnite ammo box, the upgraded version an ammo box can spawn as.
- `class` **`fort_loot_pool_supply_drop`** (line 13083) — Rolls the loot of a Fortnite supply drop.
- `class` **`fort_loot_pool_food_box`** (line 13088) — Rolls the loot of a Fortnite food box.

## Verse Digest Definition

```verse
LootPools<public> := module:
    # Verse path: /Fortnite.com/LootPools
    using {/Verse.org/Native}
    using {/UnrealEngine.com/LootPools}
    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a regular Fortnite chest.
    fort_loot_pool_chest<public> := class<concrete><final>(loot_pool):

    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a rare Fortnite chest, the upgraded version a regular chest can spawn as.
    fort_loot_pool_chest_rare<public> := class<concrete><final>(loot_pool):

    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a Fortnite ammo box.
    fort_loot_pool_ammo_box<public> := class<concrete><final>(loot_pool):

    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a rare Fortnite ammo box, the upgraded version an ammo box can spawn as.
    fort_loot_pool_ammo_box_rare<public> := class<concrete><final>(loot_pool):

    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a Fortnite supply drop.
    fort_loot_pool_supply_drop<public> := class<concrete><final>(loot_pool):

    @available {MinUploadedAtFNVersion := 4310}
    @experimental
    # Rolls the loot of a Fortnite food box.
    fort_loot_pool_food_box<public> := class<concrete><final>(loot_pool):
```

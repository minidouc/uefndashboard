# `/Fortnite.com/Progression`

- **Import**: `using { /Fortnite.com/Progression }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 2

## Types & Declarations

- `class` **`fort_quest_category`** (line 2420) — A category in the Fortnite quest UI.
- `class` **`fort_quest_collection`** (line 2424) — The quest collection whose quests show in the Fortnite quest UI; only quests implementing `has_description` display. `has_icon`, `has_objective` and `has_quest_rewards` supply a shown quest's badge, progress and rewards.

## Verse Digest Definition

```verse
@available {MinUploadedAtFNVersion := 4300}
# Module import path: /Fortnite.com/Progression
(/Fortnite.com:)Progression<public> := module:
    using {/Verse.org}
    using {/UnrealEngine.com}
    # A category in the Fortnite quest UI.
    fort_quest_category<native><public> := class<abstract>((/UnrealEngine.com:)Progression.quest_category):

    # The quest collection whose quests show in the Fortnite quest UI; only quests implementing `has_description` display.
    # `has_icon`, `has_objective` and `has_quest_rewards` supply a shown quest's badge, progress and rewards.
    fort_quest_collection<native><public> := class<final>((/Verse.org:)Progression.quest_collection):
```

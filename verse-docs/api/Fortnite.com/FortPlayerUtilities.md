# `/Fortnite.com/FortPlayerUtilities`

- **Import**: `using { /Fortnite.com/FortPlayerUtilities }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 0

## Verse Digest Definition

```verse
# Module import path: /Fortnite.com/FortPlayerUtilities
FortPlayerUtilities<public> := module:
    using {/Verse.org/Native}
    using {/Verse.org/SpatialMath}
    using {/UnrealEngine.com/Temporary/SpatialMath}
    using {/Verse.org/Simulation}
    # Sends `InPlayer` back to the main game lobby.
    (InPlayer:player).SendToLobby<native><public>()<transacts>:void

    # Succeeds if `InAgent` is spectating the experience. Fails otherwise.
    (InAgent:agent).IsSpectator<native><public>()<transacts><decides>:void

    # Returns an `[]player`s currently spectating `InPlayer`.
    (InPlayer:player).GetPlayersSpectating<native><public>()<transacts>:[]player

    # Returns the agent a spectator is currently spectating, fails if the spectator isn't spectating or isn't spectating an agent.
    (InAgent:agent).GetSpectatedAgent<native><public>()<decides><reads>:agent

    # Returns an `[]agent`s currently spectating `InAgent`.
    (InAgent:agent).GetSpectators<native><public>()<transacts>:[]agent

    # Respawns the character for `InAgent` at the provided `RespawnPosition` and applies the yaw of `RespawnRotation`.
    (InAgent:agent).Respawn<native><public>(RespawnPosition:(/UnrealEngine.com/Temporary/SpatialMath:)vector3, RespawnRotation:(/UnrealEngine.com/Temporary/SpatialMath:)rotation)<transacts>:void

    @available {MinUploadedAtFNVersion := 4400}
    # Respawns the character for `InAgent` at the translation of `RespawnTransform` and applies the yaw of its rotation.
    (InAgent:agent).Respawn<native><public>(RespawnTransform:(/Verse.org/SpatialMath:)transform)<transacts>:void
```

# `/Fortnite.com/Vehicles`

- **Import**: `using { /Fortnite.com/Vehicles }`
- **Source digest**: `Fortnite.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 2

## Types & Declarations

- `interface` **`fort_vehicle`** (line 1937) — Main API implemented by Fortnite vehicles.
- `class` **`fort_vehicle_seat`** (line 2012) — Represents a seat in a `fort_vehicle`.

## Verse Digest Definition

```verse
# Module import path: /Fortnite.com/Vehicles
Vehicles<public> := module:
    using {/Verse.org/Native}
    using {/Verse.org/SpatialMath}
    using {/UnrealEngine.com/Temporary/SpatialMath}
    using {/Verse.org/Simulation}
    using {/Fortnite.com/Game}
    using {/Fortnite.com/Characters}
    # Returns the `fort_vehicle` for `InCharacter`.
    # Fails if `InCharacter` is not associated with a `fort_vehicle`.
    (InCharacter:fort_character).GetVehicle<native><public>()<transacts><decides>:fort_vehicle

    # Main API implemented by Fortnite vehicles.
    fort_vehicle<native><public> := interface<unique><epic_internal>(positional, healthful, damageable, game_action_causer, showable):
        # Succeeds if this `fort_vehicle` is standing on ground.
        IsOnGround<public>()<transacts><decides>:void

        # Succeeds if this `fort_vehicle` is standing in air.
        IsInAir<public>()<transacts><decides>:void

        # Succeeds if this `fort_vehicle` is standing in water.
        IsInWater<public>()<transacts><decides>:void

        @deprecated {Message := "Use `GetOccupants` instead. To convert to `fort_character`, use `for (Agent : Vehicle.GetOccupants(), Character := Agent.GetFortCharacter[])\{ Character \}`."}
        GetPassengers<public>()<transacts>:[]fort_character = external {}

        # Returns an array with all `agent` currently occupying the vehicle.
        GetOccupants<public>()<reads>:[]agent

        # Returns an array with all the current drivers of the vehicle, which is usually a single agent.
        GetDrivers<public>()<reads>:[]agent

        # Returns the fuel state of the vehicle. If the vehicle uses fuel, this value will be between 0.0 and `GetFuelCapacity`. Otherwise, this value will be -1.0.
        GetFuelRemaining<public>()<transacts>:float

        # Returns the maximum fuel capacity of the vehicle. If the vehicle uses fuel, this value will be between 1.0 and Inf. Otherwise, this value will be -1.0.
        GetFuelCapacity<public>()<transacts>:float

        # Sets remaining amount of fuel. Clamped between 0.0 and max fuel capacity.
        SetFuelRemaining<public>(Amount:float)<transacts>:void

        # Teleports the `fort_vehicle` to the specified `Position` and `Rotation`.
        TeleportTo<public>(Position:(/UnrealEngine.com/Temporary/SpatialMath:)vector3, Rotation:(/UnrealEngine.com/Temporary/SpatialMath:)rotation)<transacts><decides>:void

        @available {MinUploadedAtFNVersion := 4400}
        # Teleports the `fort_vehicle` to the specified `Position` and `Rotation`.
        TeleportTo<public>(Position:(/Verse.org/SpatialMath:)vector3, Rotation:(/Verse.org/SpatialMath:)rotation)<transacts><decides>:void

        # The current speed of the vehicle in m/s.
        var<private> Speed<public>:float

        # Amount of fuel used per second while driving.
        var<private> FuelUsageDriving<public>:float

        # Amount of fuel used per second while boosting.
        var<private> FuelUsageBoosting<public>:float

        # Amount of fuel used per second while idle.
        var<private> FuelUsageIdle<public>:float

        # Sets amount of fuel used per second while driving.
        SetFuelUsageDriving<public>(Value:float)<transacts>:void

        # Sets amount of fuel used per second while boosting.
        SetFuelUsageBoosting<public>(Value:float)<transacts>:void

        # Sets amount of fuel used per second while idle.
        SetFuelUsageIdle<public>(Value:float)<transacts>:void

        # The boost state of the vehicle. If the vehicle uses boost, this value will be between 0.0 and `BoostCapacity`. Otherwise, this value will be false.
        var<private> BoostRemaining<public>:?float

        # The maximum boost capacity of the vehicle. If the vehicle uses boost, this value will be between 1.0 and Inf. Otherwise, this value will be false.
        var<private> BoostCapacity<public>:?float

        # Removes the specified agent from the vehicle. Fails if the agent is not in the vehicle.
        RemoveAgent<public>(InAgent:agent)<transacts><decides>:void

        # Removes all occupying agents from the vehicle.
        RemoveAll<public>()<transacts>:void

        # Attempts to add the agent to the `fort_vehicle`. If there are no empty seats, or the agent cannot otherwise be placed in the vehicle, the operation fails.
        AddAgent<public>(InAgent:agent)<transacts><decides>:void

        # Returns an array of all `fort_vehicle_seat`s in the `fort_vehicle`.
        GetSeats<public>()<reads>:[]fort_vehicle_seat

    # Represents a seat in a `fort_vehicle`.
    fort_vehicle_seat<native><public> := class<unique><epic_internal>:
        # Succeeds if this is a driver seat.
        IsDriverSeat<native><public>()<decides><reads>:void

        # The `agent` currently occupying this seat, if any.
        var<private> Occupant<public>:?agent

        # Attempts to seat `Agent` into this seat. Fails if the seat is occupied or the agent cannot be seated. Setting the occupant to `false` will remove any seated agent.
        SetOccupant<native><public>(Value:?agent)<transacts><decides>:void

        # The `fort_vehicle` this seat belongs to.
        var<private> Vehicle<public>:fort_vehicle
```

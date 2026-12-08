# `/UnrealEngine.com/Progression`

- **Import**: `using { /UnrealEngine.com/Progression }`
- **Source digest**: `UnrealEngine.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 9

## Types & Declarations

- `class` **`quest_category`** (line 301) — A category to represent a set of quests, usually for UI purposes.
- `interface` **`has_quest_presentation`** (line 309) — Implement on a quest to control presentation settings.
- `class` **`entitlement_quest_reward`** (line 334) — Grants an entitlement to each eligible participant.
- `class` **`progress_objective`** (line 346) — Tracks numeric progress toward a required threshold; complete when `Progress >= RequiredProgress`. A commanded `Complete()` succeeds at any progress and does not advance it.
- `class` **`basic_quest`** (line 367) — A quest that auto-completes when its `Objective` is or becomes `Complete`, and grants its `Rewards` once over the quest's live memberships on a succeeding completion. Represents the "Do X, Get Y" paradigm for goal setting: for example, pick up 5 apples, where each apple picked up adds progress, and on completion a reward is distributed to the participants set to receive.
- `interface` **`has_quest_rewards`** (line 399) — Implemented by quests that carry a reward list.
- `class` **`quest_reward_error`** (line 420) — Returned when a reward cannot be granted.
- `struct` **`quest_reward_grant_event_data`** (line 423) — Delivered by `quest_reward.GrantEvent`.
- `class` **`quest_reward`** (line 434) — A unit of payout a quest hands to its memberships. Subclass it to grant anything: an item, currency, experience or an unlock. * Grant 100 gold to every participant set to receive when the quest completes. * Unlock the next area for the whole server. * Grant a bonus reward to participants whose membership `Info` matches a condition.

## Verse Digest Definition

```verse
# Verse path: /UnrealEngine.com
using {/Verse.org/Native}
@available {MinUploadedAtFNVersion := 4300}
# Module import path: /UnrealEngine.com/Progression
(/UnrealEngine.com:)Progression<public> := module:
    using {/Verse.org/Presentation}
    using {/Verse.org/Assets}
    # A category to represent a set of quests, usually for UI purposes.
    quest_category<native><public> := class<abstract><unique><castable>(has_icon, has_description):
        # Relative ordering among categories; lower values sort first.
        SortOrder<native><public>:rational

        # The category this one is nested under; `false` is a top-level category.
        Parent<native><public>:?quest_category = external {}

    # Implement on a quest to control presentation settings.
    has_quest_presentation<native><public> := interface(has_icon, has_description):
        # Sets `ShowNotification` and refreshes this quest in the quest UI; an unchanged write does nothing.
        SetShowNotification<final><native_callable><public>(InShowNotification:logic)<transacts>:void = external {}

        # Sets `AllowFavorite` and refreshes this quest in the quest UI; an unchanged write does nothing.
        SetAllowFavorite<final><native_callable><public>(InAllowFavorite:logic)<transacts>:void = external {}

        # Sets `Categories` and refreshes this quest in the quest UI; an unchanged write does nothing.
        SetCategories<final><native_callable><public>(InCategories:[]quest_category)<transacts>:void = external {}

        # Whether notifications play for this quest.
        # Write it with `SetShowNotification`.
        var<private> ShowNotification<native><public>:logic

        # Whether players may favorite this quest.
        # Write it with `SetAllowFavorite`.
        var<private> AllowFavorite<native><public>:logic

        # The categories this quest is grouped under; an empty array leaves it uncategorized.
        # Write it with `SetCategories`.
        var<private> Categories<native><public>:[]quest_category

    using {/Verse.org}
    using {/UnrealEngine.com/Marketplace}
    # Grants an entitlement to each eligible participant.
    entitlement_quest_reward<native><public> := class(quest_reward):
        # The entitlement type to grant.
        Entitlement<native><public>:concrete_subtype(entitlement)

        # Quantity per participant; `1` by default, not clamped or validated.
        Quantity<native><public>:int = external {}

        # Skips memberships whose participant is not a player agent.
        OnGrant<override><native><final>(Memberships:[](/Verse.org:)Progression.quest_membership)<transacts>:void

    # Tracks numeric progress toward a required threshold; complete when `Progress >= RequiredProgress`.
    # A commanded `Complete()` succeeds at any progress and does not advance it.
    progress_objective<native><public> := class((/Verse.org:)Progression.objective):
        # Returns progress in `"X / Y"` format.
        GetProgress<override><native><final>()<reads>:message

        # Sets current progress, clamped to `[0, RequiredProgress]`.
        SetProgress<native><final><public>(InProgress:float)<transacts>:void

        # Sets the target progress; a negative or NaN value becomes `0`.
        # Lowering it below `Progress` re-clamps `Progress` to the new target and fires `ProgressEvent`.
        SetRequiredProgress<native><final><public>(InRequiredProgress:float)<transacts>:void

        # Current progress toward `RequiredProgress`; an authored value is clamped to `[0, RequiredProgress]` at activation.
        # Write it with `SetProgress`.
        var<private> Progress<native><public>:float = external {}

        # Target progress for completion; an authored value is not clamped, and `0` reads complete from activation.
        # Write it with `SetRequiredProgress`.
        var<private> RequiredProgress<native><public>:float

    # A quest that auto-completes when its `Objective` is or becomes `Complete`, and grants its `Rewards` once over the quest's live memberships on a succeeding completion.
    # Represents the "Do X, Get Y" paradigm for goal setting: for example, pick up 5 apples, where each apple picked up adds progress, and on completion a reward is distributed to the participants set to receive.
    basic_quest<native><public> := class<abstract>((/Verse.org:)Progression.quest, (/Verse.org:)Progression.has_objective, has_quest_rewards):
        # Succeeds if this quest may be activated: this quest's own errors concatenated with the inner `Objective`'s `CanActivate` errors.
        CanActivate<override><native><native_callable>()<reads>:result(void, [](/Verse.org:)Progression.objective_error)

        # Succeeds if this quest may be deactivated: this quest's own errors concatenated with the inner `Objective`'s `CanDeactivate` errors.
        CanDeactivate<override><native><native_callable>()<reads>:result(void, [](/Verse.org:)Progression.objective_error)

        # Succeeds if this quest may be completed: this quest's own errors concatenated with the inner `Objective`'s `CanComplete` errors.
        CanComplete<override><native><native_callable>(Reason:(/Verse.org:)Progression.complete_objective_reason)<reads>:result(void, [](/Verse.org:)Progression.objective_error)

        # Called when this quest activates; propagates the activation to the `Objective`.
        OnActivate<override><native><native_callable>()<transacts>:void

        # Called when this quest deactivates; propagates to the `Objective`.
        OnDeactivate<override><native><native_callable>()<transacts>:void

        # Called when this quest completes; grants `Rewards` only for a `succeed_objective_reason`.
        OnComplete<override><native><native_callable>(Reason:(/Verse.org:)Progression.complete_objective_reason)<transacts>:void

        # Called when a participant joins this quest; enrolls `agent_quest_participant` memberships as `Objective` contributors when `Info` has `Contribute` and that `Objective` tracks them.
        OnJoin<override><native><native_callable>(Participant:(/Verse.org:)Progression.quest_participant, Info:(/Verse.org:)Progression.quest_participant_info)<transacts>:void

        # Called when a participant abandons this quest; withdraws an `agent_quest_participant` membership's `Objective` contribution, mirroring `OnJoin`.
        OnAbandon<override><native><native_callable>(Participant:(/Verse.org:)Progression.quest_participant, Info:(/Verse.org:)Progression.quest_participant_info)<transacts>:void

        # Writes `Objective`, moves the contributing agents across and activates it if this quest is still running; completes this quest if the new objective is already complete.
        SetObjective<override><native><final>(InObjective:(/Verse.org:)Progression.objective)<transacts>:void

        # Writes `Rewards` and refreshes what this quest shows in the quest UI.
        SetRewards<override><native><final>(InRewards:[]quest_reward)<transacts>:void

    # Implemented by quests that carry a reward list.
    has_quest_rewards<native><public> := interface:
        # Grants every reward in `Rewards`, in array order, to the memberships whose `Info` has `Receive` and that `CanReceive` accepts for it, and returns the recipients of each reward whose `Grant` succeeded.
        # An error means not everything was granted: rewards whose `Grant` succeeded stay granted, and the errors are every failing `Grant`'s, concatenated.
        GrantRewards<final><native_callable><public>(Memberships:[](/Verse.org:)Progression.quest_membership)<transacts>:result([quest_reward][](/Verse.org:)Progression.quest_membership, []quest_reward_error) = external {}

        # Returns what `GrantRewards` would grant right now.
        # A reward whose `CanGrant` refuses is omitted, and an empty list is a reward that pays nobody.
        PreviewRewards<final><public>(Memberships:[](/Verse.org:)Progression.quest_membership)<reads>:[quest_reward][](/Verse.org:)Progression.quest_membership = external {}

        # Replaces the reward list; nothing is granted and no event fires.
        SetRewards<native_callable><public>(InRewards:[]quest_reward)<transacts>:void = external {}

        # Succeeds if `Membership` may receive `Reward` from this quest; the default accepts everyone.
        # A refusal drops that membership from that reward's list and is not an error.
        CanReceive<public>(Membership:(/Verse.org:)Progression.quest_membership, Reward:quest_reward)<reads>:result(void, []quest_reward_error) = external {}

        # The rewards `GrantRewards` pays to eligible memberships.
        # Write it with `SetRewards`.
        var<protected> Rewards<native><public>:[]quest_reward = external {}

    # Returned when a reward cannot be granted.
    quest_reward_error<native><public> := class<abstract><computes><castable>:

    # Delivered by `quest_reward.GrantEvent`.
    quest_reward_grant_event_data<native><public> := struct<epic_internal>:
        # The reward that was granted.
        Reward<native><public>:quest_reward

        # The memberships the reward was issued to, which may be empty.
        Recipients<native><public>:[](/Verse.org:)Progression.quest_membership

    # A unit of payout a quest hands to its memberships. Subclass it to grant anything: an item, currency, experience or an unlock.
    #   * Grant 100 gold to every participant set to receive when the quest completes.
    #   * Unlock the next area for the whole server.
    #   * Grant a bonus reward to participants whose membership `Info` matches a condition.
    quest_reward<native><public> := class<abstract><unique><castable>(has_icon, has_description):
        # Grants this reward over `Memberships` and returns the ones it handed to `OnGrant`: asks `CanGrant`, keeps the memberships `CanReceive` accepts, collapses duplicates and hands that set to `OnGrant`.
        # A `CanGrant` refusal is the only error: nothing is delivered and the guard's own errors come back.
        Grant<native><final><public>(Memberships:[](/Verse.org:)Progression.quest_membership)<transacts>:result([](/Verse.org:)Progression.quest_membership, []quest_reward_error)

        # Returns the memberships `Grant` would pay right now; runs no payout and fires nothing.
        Preview<native><final><public>(Memberships:[](/Verse.org:)Progression.quest_membership)<reads>:[](/Verse.org:)Progression.quest_membership

        # Succeeds if this reward may be granted at all; the default succeeds, and a veto is an error return.
        CanGrant<native><native_callable><public>()<reads>:result(void, []quest_reward_error)

        # Succeeds if `Membership` may receive this reward; the default succeeds, and a refusal drops that membership from the grant and is not an error on `Grant`.
        CanReceive<native><native_callable><public>(Membership:(/Verse.org:)Progression.quest_membership)<reads>:result(void, []quest_reward_error)

        # Delivers this reward over `Memberships`, the ones `CanReceive` accepted.
        OnGrant<native_callable><protected>(Memberships:[](/Verse.org:)Progression.quest_membership)<transacts>:void

        # Signaled after `Grant` handed its recipients to `OnGrant`.
        GrantEvent<native><final><public>:listenable(quest_reward_grant_event_data) = external {}
```

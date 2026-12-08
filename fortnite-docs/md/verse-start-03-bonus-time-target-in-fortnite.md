---
title: "3. Bonus Time Target"
slug: "verse-start-03-bonus-time-target-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-start-03-bonus-time-target-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-10-16T21:00:06.788+00:00"
---

# 3. Bonus Time Target

> Reward players with a surprise extra target that can add precious seconds to the game!

In this step, you will create a special target that awards extra time when a player hits it. The target pops up randomly when hitting positive scoring targets, and the odds that it will pop up increase until it appears.

## Modify Your Island

1. Select the **Combo Target** in the viewport.
2. Press the **Alt** key, then left-click the axis widget, and drag a duplicate target to the front of your shooting gallery. This is the **bonus time target**.
3. In the **Details** panel, set the **TargetType** to **Dancing**.

## Write Verse Code

> **NOTE**
> This page guides you step by step through the code changes, but if you want to check your work, review the [Complete Code](https://dev.epicgames.com/documentation/fortnite/verse-start-03-bonus-time-target-in-fortnite#complete-code) section for the final result.

1. Open the `shooting_range_manager_device.verse` file.
2. Add the following library to support random number generation.
3. Add the following variables to store the target device reference and related properties. The time duration and reward variables are in seconds.
4. Add the `OnBonusTimeTargetHit` callback method that increases the timer.
5. Modify the `OnBegin` method to set up the bonus time target event subscription and disable it.
6. Modify the `StartTimer` method to set the timer's maximum and active durations.
7. Modify the `AdjustScore` method to randomly make the bonus time target appear based on how many Good Targets you hit.
8. Save and build your Verse code.

## Complete Code

## Bring It Together

1. Select the **shooting_range_manager_device** in the viewport or **Outliner** panel.
2. In the **Details** panel, set **BonusTimeTarget** to the bonus time target.
3. Push your changes and playtest your island.
  
  1. Verify that the bonus time target appears occasionally after shooting positive scoring targets.

## Ready for More?

- [4. Weapon Leveling System](https://dev.epicgames.com/documentation/fortnite/verse-start-04-weapon-leveling-system-in-fortnite)

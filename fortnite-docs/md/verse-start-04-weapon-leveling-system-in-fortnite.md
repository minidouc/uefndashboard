---
title: "4. Weapon Leveling System"
slug: "verse-start-04-weapon-leveling-system-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-start-04-weapon-leveling-system-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-10-16T21:00:06.793+00:00"
---

# 4. Weapon Leveling System

> Switch weapons while stringing combos.

In this step, you will create a gun game-style weapon-leveling system in Verse that uses an [Item Granter](https://dev.epicgames.com/documentation/fortnite/using-item-granter-devices-in-fortnite-creative) device to give players a new weapon when they complete a combo.

## Modify Your Island

1. Select the **Island Settings** device in the viewport or **Outliner** panel.
2. In the **Details** panel, set the following parameters:
  
  1. Set **Infinite Reserve Ammo** to **True**.
  2. Set **Infinite Magazine Ammo** to **False**. This change requires the player to reload, an essential aspect of many Fortnite weapons.
3. Select the **Item Granter **device in the viewport or **Outliner** panel.
4. In the **Details** panel, set the following parameters:
  
  1. Set **On Grant Action** to **Clear Inventory**.
  2. Set **Grant** to **Current Item**.
  3. Remove all elements from the **Index List**, then add the following five elements:
    
    1. Assault Rifle L1
    2. Lever Action Rifle L2
    3. Heavy Shotgun L3
    4. Six Shooter L4
    5. Hand Cannon L5
  4. Set **Receiving Players** to **All**.
  5. Set **Grant on Cycle** to **True**.
  6. Set **Grant on Game Start** to **True**.
  7. Remove the **Enable and Grant Item** function bindings.
5. Select the **Score Manager** device in the viewport or **Outliner** panel.
6. In the **Details** panel, set **Display Score Update** **on HUD** to **True**.

## Write Verse Code

> **NOTE**
> This page guides you step by step through the code changes, but if you want to check your work, review the [Complete Code](https://dev.epicgames.com/documentation/fortnite/verse-start-04-weapon-leveling-system-in-fortnite#complete-code) section for the final result.

1. Open the `shooting_range_manager_device.verse` file.
2. Add the following variables to store a reference to the item granter device and track item level properties.
3. Add the `IncreaseWeaponLevel` method to increase the weapon level variable and cycle to the next item.
4. Modify the `OnComboTargetHit` method to call `IncreaseWeaponLevel`.
5. Modify the `AdjustScore` method to multiply the score awarded by the weapon level.
6. Save and build your Verse code.

## Complete Code

## Bring It Together

1. Select the **shooting_range_manager_device** in the viewport or **Outliner** panel.
2. In the **Details** panel, set ItemGranter to the Item Granter device.
3. Push your changes and playtest your island.
  
  1. Verify the weapon swaps after hitting a combo target, up to 5 times. At the 5th level, it stays the same.
  2. Verify the incoming score multiplies by the weapon level.

## Ready for More?

- [5. Refactor and Refine](https://dev.epicgames.com/documentation/fortnite/verse-start-05-refactor-and-refine-in-fortnite)

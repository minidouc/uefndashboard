---
title: "3. Build a Shooting Gallery"
slug: "first-island-03-build-a-shooting-gallery-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/first-island-03-build-a-shooting-gallery-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2026-04-02T21:00:03.716+00:00"
---

# 3. Build a Shooting Gallery

> Add some target devices to build your gallery and a barrier to keep players from getting too close.

Time to add some targets for the player to shoot!

> **NOTE**
> Throughout this tutorial, we will be referring to targets as **good targets** and **bad targets**. The good targets are the ones that earn the player points when successfully shot. The bad targets cause the player to lose points if hit.

## Devices Used

- 3 x **[Target Dummy Track](https://dev.epicgames.com/documentation/en-us/fortnite-creative/using-target-dummy-track-devices-in-fortnite-creative)** device
- 3 x **[Target Dummy](https://dev.epicgames.com/documentation/en-us/fortnite-creative/using-target-dummy-devices-in-fortnite-creative)** device
- 1 x **[Barrier](https://dev.epicgames.com/documentation/en-us/fortnite-creative/using-barrier-devices-in-fortnite-creative)** device

## Add a Moving Target

The player scores for hitting moving targets!

1. Open the **Content Browser **and navigate through the folders to **Fortnite** > **Devices**.
2. Search for **target** to surface the target devices.
3. Drag a **Target Dummy Track** into the viewport and rotate the device by typing **90** into the green ([U-axis](https://dev.epicgames.com/documentation/fortnite/leftupforward-coordinate-system-in-unreal-editor-for-fortnite)) **Rotation** field in the Details panel. This target slides back and forth on a track.
4. In the **Details** panel, under **User Options**, customize **Target Type** to **Round**.
  
  > **INFO**
  > These round targets will be your good targets. When the player shoots one, they earn points.
5. With User Options still expanded, expand **Advanced **to show more options, then customize the following, scrolling as needed.

With these settings, the following happens:

- The target shape becomes round.
- When the target drops, it folds from the middle of the stand instead of from the bottom.
- The reset and pop-up times are randomized to reset or pop-up between three and six seconds.

## Add More Targets

Shooting one target isn’t very exciting, so you can up the pace by adding more targets.

Since this one is already customized, it's easy to copy it, then arrange the copies in a staggered pattern like a shooting gallery at a carnival.

1. Click the **Target Dummy Track** device in the viewport to select it.
2. Press the **Alt key**, then drag the **[L-axis](https://dev.epicgames.com/documentation/fortnite/leftupforward-coordinate-system-in-unreal-editor-for-fortnite) arrow** to create a  duplicate target.
  
  *[Video: kaltura V_mmRzzd]*
  
  > **TIP**
  > You can drag an item by any axis to make a copy while pressing the **Alt **key. The axis you select limits the direction you can drag it: left or right, up or down, forward or backward. Clicking the right angle where two axes meet lets you drag the object on two axes.
3. Duplicate the target until you have three.
4. Use the grid on the floor to **translate (move) **the targets into a staggered pattern.

> **TIP**
> To create even more random behavior, alter the Random Reset and Pop-Up Delay times on the duplicate target dummies so they don't behave identically.

## Add a Non-Moving Target

Using sliding targets adds one layer of complexity to the shooting gallery because a moving target is harder to shoot at than one that doesn't move.

On this step, add a second layer of complexity by adding a non-moving target that a player should **not **hit, and deduct points if the player does hit it!

1. In the **Content Browser**, search for **target** again.
2. This time, drag the **Target Dummy** into the viewport. Unlike the first target, this one doesn't move on a track. Instead, it swings between knockdown and stand-up positions.
  
  > **NOTE**
  > This target will be your **bad target**. If the player shoots one, they lose points.
  
  *[Video: kaltura V_wgmd9n]*
3. In the **Details **panel, under **User Options**, set **Target Type** to **Teddy Bear**, then expand **Advanced **to set the following values:

These settings cause the target to start in the down position, then pop up randomly.

## Add a Barrier

To control player movement and prevent the player from getting close to the targets as they're shooting, you'll create a barrier that keeps the player at a distance.

1. In the **Content Browser**, search for **barrier**.
2. Drag the **Barrier** device into the viewport and place it in front of the target devices.
3. In the **Details** panel, under **User Options**, set the **Barrier Depth**, **Barrier Width**, and **Barrier Height** options to make the barrier the same size as the shooting gallery area. Use the **transform arrows** to reposition it as needed.
4. Open the **Barrier Material** dropdown menu and select **Clear** from the menu options. This makes the barrier see-through.
5. Scroll down to the **Block Weapon Fire** and **uncheck** the option.

When players spawn into the game, they can wander around the area behind the barrier, but can't enter the shooting gallery area.

## Next Up

- [4. Playtest Your Island](https://dev.epicgames.com/documentation/fortnite/first-island-04-playtest-your-island-in-fortnite)

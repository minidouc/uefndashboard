---
title: "40.10 Fortnite Ecosystem Updates and Release Notes"
slug: "40-10-fortnite-ecosystem-updates-and-release-notes"
url: "https://dev.epicgames.com/documentation/fortnite/40-10-fortnite-ecosystem-updates-and-release-notes?lang=en-us"
locale: "en-us"
updated_at: "2026-04-01T21:00:04.679+00:00"
---

# 40.10 Fortnite Ecosystem Updates and Release Notes

> Find out what's new with the 40.10 release of Fortnite on April 1st!

The *Star Wars*™ toolset for building your galaxy continues to expand with **over 230 new sound effects**, a standard variant of the Enhanced Mandalorian Jetpack, and Vehicle Exposure for the X-wing, and Armored Assault Tank (AAT) in the Star Wars Vehicle Gallery.

New behavior has been added to the Prop Mover when physics is enabled. The new push option for On Prop Collision Behavior allows it to move physics-enabled props.

You’ll also find new items like the **Slapperoni Pizza**, weapons including the **Foundation Rift Rifle**, and Prefabs and Galleries from **Supernova Academy**.

## Expand Your Galaxy with New STAR WARS™ Content

The *STAR WARS* toolset for building your galaxy continues to expand! Check out the updates below, along with the [Working With STAR WARS™ Islands](https://dev.epicgames.com/documentation/fortnite/working-with-star-wars-islands-in-fortnite)reference guide to view the full feature set.

### STAR WARS Sound Effects

- Bring next-level immersion to your game with over 230 sound effects, from environmental ambience to lightsaber hums to Jawa vocalizations, and many more to add to your STAR WARS islands.

- You can add these sounds to your island with tools like the [Audio Player](https://dev.epicgames.com/documentation/fortnite/using-audio-player-devices-in-unreal-editor-for-fortnite) device and [audio tracks](https://dev.epicgames.com/documentation/unreal-engine/cinematic-audio-track-in-unreal-engine?application_version=5.5) in Sequencer.

The [STAR WARS Brand Rules](https://dev.epicgames.com/documentation/fortnite/star-wars-brand-rules-in-fortnite) have been updated to include the new sound effects.

### New Items and Vehicle Exposure

- **Standard Mandalorian Jetpack**: A standard variant of the Enhanced Mandalorian Jetpack for hovering and moving above ground for a short period. Create varying gameplay between the two jet packs.
- **Vehicle Exposure**: The X-wing and Armored Assault Tank (AAT) are now available in the ***Star Wars* Vehicle Gallery**. In UEFN, the assets are also available in the **Cinematic Vehicles** folder, and come with components for animating in [Sequencer](https://dev.epicgames.com/documentation/fortnite/sequencer-and-control-rig-in-unreal-editor-for-fortnite).

*[Video: kaltura V_HyCt33]*

## Debug Commands

We’ve added more commands to help you efficiently debug your projects. Here’s what's new in 40.10:

- **Flight Phasing**:  Enables or disables collisions while you are in flight mode. Flight is enabled separately.
- **Flight Speed**:  Update your flight speed while you are in flight mode. Flight is enabled separately.
- **Set Shield**:  Set shield value based on max percentage. Shields are enabled separately.

## Voice Chat Upgrade

New island options have been added to enable higher levels of player immersion with Game Chat. In addition to **Attenuation**, you can now enable and tune:

- **Spatialization**: Voices emit from player characters in the game world.
- **Occlusion**: Spatialized voices become quieter when an obstacle is between the speaker and the listener.
- **Focused Listening**: Spatialized voices are louder in front of the listener than to the side or behind.

## Sponsored Row Update: Pause Without Canceling Campaigns

You can now publish new versions of your island without automatically canceling active or scheduled Sponsored Row campaigns.

With Campaign Version Continuity:

- Publishing a new island version does not cancel your campaign.
- Active campaigns are paused during Ad Policy review or campaign payment failures.
- If approved, your campaign reactivates.
- If rejected, your campaign remains paused until a compliant release is approved.

## Content Browser and Inventory Updates

### Device Updates and Fixes

**Prop Mover Physics Update**

New behavior has been added to the prop mover when physics is enabled. The added push option for **On Prop Collision** Behavior allows for the Prop Mover to move physics props.

> **NOTE**
> The Prop Mover ignores the collision of non-physics props when set to **push** and this option is not available when physics is disabled.

### New Weapons

- Chapter 6 Striker AR
- The Foundation Rift Rifle
- Ice King Gauntlets
- Seven Power Gloves
- Foundation Power Gloves

### New Items

- Slapperoni Pizza
- Slapperoni Slice

### New Prefabs & Galleries

- Supernova Academy Floor Gallery
- Supernova Academy Wall Gallery
- Supernova Academy Roof Gallery
- Supernova Academy Indoor Prop Gallery
- Supernova Academy Outdoor Prop Gallery
- Supernova Academy Institute
- Supernova Academy Laboratory

## New or Updated Documentation

## Touch Action Wrapper Widget

The new **Touch Action Wrapper Widget** enables players to tap HUD elements to trigger game actions on mobile, by combining UI Widgets with a Touch Action Wrapper and a `InputAction` property.

## New Device Design Examples

**Creature Placer Device Design Examples**

Ready for some inspiration on how to use this versatile feature? Use the [Creature Placer](https://dev.epicgames.com/documentation/fortnite/creature-placer-device-design-examples-in-fortnite) device to set up exactly when, where, and how creatures spawn on your island across a number of game modes!

## Release Notes

## Community Bug Fixes

The following fixes address issues submitted to us on the forums. Thank you for your patience and for reporting these issues!

- Fixed an issue where shooting an Explosive Goo Gun while infinite magazine ammo is enabled caused the goo to become unstable.
  
  - [Forum Report](https://forums.unrealengine.com/t/shooting-an-explosive-goo-gun-while-infinite-magazine-ammo-is-enabled-causes-the-goo-to-become-unstable/2694730)
- Fixed an issue where the Port-A-Bunker was spawning inside of the terrain.
  
  - [Forum Report](https://forums.unrealengine.com/t/port-a-bunker-spawns-in-landscape/1928934)
- Fixed an issue where the Infinity Blade was using the slam attack if a player jumped while having the zero gravity effect applied.
  
  - [Forum Report](https://forums.unrealengine.com/t/infinity-blade-uses-its-slam-attack-if-the-player-jumps-while-having-the-zero-gravity-effect-applied/2701820)
- Fixed an issue where the Scout Spire laser was not dealing damage on published islands.
  
  - [Forum Report](https://forums.unrealengine.com/t/the-scout-spire-devices-weapon-is-broken-on-published-islands/2703418)
- Fixed an issue where swapping Details and Icon components was not working properly on Fortnite items.
  
  - [Forum Thread](https://forums.unrealengine.com/t/swapping-out-details-icon-components-doesnt-fully-work-on-fortnite-items/2662011)

For a full list of all scheduled fixes for 40.10, refer to [this](https://forums.unrealengine.com/search?q=%27Closed%27%20as%20%27Fixed%27.%20The%20issue%20will%20be%20addressed%20in%2040.10.%20order%3Alatest) search on the Epic Developer Community Forums.

## Fortnite Ecosystem Updates and Fixes

Fixes:

- Fixed an issue on Desktop games where the player would stop crouching when aiming down sights and while shooting some of the crossbow weapons.
- Fixed an issue where the phone tool was overlapping the new UI health bar in Creative.

## Brand Island Updates and Fixes

New:

- The *Star Wars*™ cinematic vehicles have been moved from the **Vehicles** folder to a **Cinematic Vehicles** folder.

Fixes:

- Fixed notification spam when being granted a Force power.
- Fixed explosion VFX not spawning after one second.
- Fixed an issue where the brand selection on island templates would show the wrong brand by default.
- Fixed a known issue where posing the AT-AT vehicle control rig caused the mesh for the feet to disconnect, breaking the rig.

## UEFN Updates and Fixes

New:

- Added the possibility to edit GameplayEffect parameters before applying them.
- Added support for the iOS Core Technology (CT) token for real money transactions on mobile.
- The UEFN In-Island Transaction entitlement catalog now displays entitlement validation errors.
- The DirectX 11 option from the Rendering Mode setting under Video Settings has been removed.
- Units for speed in the Verse Vehicle API have been updated from km/s to m/s.

Fixes:

- Fixed the **Falcon Eye Sniper** toggle zoom input opening the inventory instead of toggling scope mode.
- Fixed the **Falcon Scout** not working with gamepad input.
- Fixed the **Ballistic Shield** failing to block many weapons.
- Fixed phone tool previews that move on grid-snapping to world origin.
- Fixed **Editor Preferences **and **Keyboard Shortcuts** shortcuts not opening their respective windows.
- Fixed a rendering issue in the geometry selection for extrude material.
- Fixed a crash that could occur when placing a **Custom Verse UMG Button** inside a Canvas panel.

### Physics

Fixes:

- The **Allow Sliding** island setting can now be toggled to disable and enable sliding with the **Physics** pawn.
- Carryable prop can no longer be held when interacting with vehicles.
- Physics pawn now takes damage when submerged under water.

## Scene Graph

Fixes:

- Fixed a bug that prevented overridden tags to copy correctly when copy/pasting entities.
- Adjusted and fixed entity and component override notifications in the outliner and details panel. Loose entities parented to the level no longer show the **added** notification in the Outliner and Details panels.

## Verse Updates and Fixes

New:

- **Scene Events** is no longer experimental. The experimental tag has been removed.

Fixes:

- Fixed a Scene Events bug where events sent directly to a component were executed before checking first that the component was in the scene.
- Fixed a Scene Events bug where events were sent to entities or components outside of the sim.

## Unreal Revision Control Updates and Fixes

Fixes:

- Fixed an issue that hid the description field and/or assets list when a large number of validation warnings were present in the **Check In Changes** dialog.
- Fixed an issue that prevented the branch graph from refocusing on a branch after selecting it in the left-hand list if the branch had not been previously synced.
- Improved performance when renaming or duplicating assets in the content browser.

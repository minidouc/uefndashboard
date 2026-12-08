---
title: "6. Use Props to Set a Theme"
slug: "first-island-06-use-props-to-set-a-theme-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/first-island-06-use-props-to-set-a-theme-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-10-16T21:00:06.704+00:00"
---

# 6. Use Props to Set a Theme

> Set the appearance of your game using props and galleries from Fortnite Creative!

The final step in this tutorial is how to make your game look like a shooting gallery. To do this, you'll be using props and gallery assets from Creative.

A **theme** is the basic concept of a game, especially in terms of how it looks. For example, the theme of this game is a shooting gallery like you might find at a carnival, so you'll want to use elements that match that theme.

A **prop** is an object you can place on your island. A prop can be furniture, walls or floors for constructing buildings, plants, or any of hundreds of other things. Props usually fit with one or more themes.

Props can be found in **prefabs** (prefabricated structures) and **galleries**, which are collections of similarly themed props. To build the theming for this game, the following galleries, props, and sound cues were used.

- **Mega Mall gallery**
- 6 x **Princess Castle Toy Bunny** prop
- 1 x **Commerce Shelve Toy 02** prop
- 1 x **Carnival Game Deactivation Laugh 01** Cue

> **TIP**
> If you add props in Fortnite Creative, you'll have your player avatar as reference for size when scaling the props.
> 
> To do this, you can use the hotkeys covered in [Hotkeys and Keybinding Shortcuts](https://dev.epicgames.com/documentation/en-us/fortnite-creative/hotkey-and-keybinding-shortcuts-in-fortnite-creative).
> 
> Changes you make in Creative during a live edit session will be saved in UEFN.

## Set the Theme in Creative

1. From the **Edit Session** in **Creative**, press the **M** key to open the **Creative Menu**, then select **Galleries**.
2. In the search box, type **mega mall**, then double-click the first thumbnail to expand the contents of this gallery.
3. Find a floor that fits your theme and double-click to add it to the **[quick bar](https://dev.epicgames.com/documentation/en-us/fortnite-creative/fortnite-creative-glossary#quickbar)** at the bottom.
4. Click **Equip** to add any other assets you want to use to the quick bar, then click **Exit** to go back to the island.
5. Select the **striped wall**, then place it on the grid and right-click to place it.
  
  *[Video: kaltura V_UiP1Ly]*
  
  Continue placing walls until you’ve surrounded the targets.
6. Select the **tile floor**, then left-click to place it in the corner of the target room.
  
  *[Video: kaltura V_OIXDYM]*
  
  Continue placing floor pieces until you have a 4 x 4 square.
7. Add a **short wall** to stop players from entering the shooting gallery.
  
  *[Video: kaltura V_KkoqGK]*
8. Create the area behind the player and add a roof to finish the level design.

Next you’re ready to add set dressing to make the project feel more polished. You’ll move back into UEFN to add set dressing, lighting, and some audio effects to finish your first island.

## Dress the Set in UEFN

**Set dressing** is when you add assets and other details to create a visually appealing environment that supports the game design and game genre.

UEFN has an abundance of assets that fit your theme.

### Add Props

Ready to add some props? You can look for toys, toy shelves, posters and anything else that gives your project that carnival vibe.

1. From the **Windows** menu, open two more **Content Browsers**.
2. In the second Content Browser window, open the **Fortnite **> **Props **folders and type **Toys **in the search bar. This surfaces toy props in the Asset View.
3. Drag the **Commerce Shelve Toys 2** into the viewport and arrange them in the scene where you think they look best.
  
  *[Video: kaltura V_UjoHI9]*
4. Next, type **Princess Toy** into the search bar and drag the **Princess Castle Toy Bunny** onto the walls in the viewport to give the idea that prizes could be won at this game.

## Add Audio

Adding sounds in video games adds a whole new layer of interest for the player. Your sound design should work well with your visual elements.

A **sound cue** is an audio object that you can use with other audio files to do things like creating **loops** (sounds that repeat) or sounds that **fade** as players move away.

UEFN provides a number of sound cues that you can find in **Sounds** under the **Fortnite** folder. You can listen to a sound cue by hovering over it then pressing the **play** icon.

Sound cues must be used with an Audio device. You'll use the **[Audio Player](https://dev.epicgames.com/documentation/en-us/fortnite-creative/using-audio-player-devices-in-fortnite-creative)** device and add the selected sound cue to it.

1. In the **Content Browser**, open the **Fortnite** > **Devices** folders and type **Audio** into the search bar.
2. Drag the **Audio Player** into the viewport and position it behind the Player Spawn Pad.
3. In the **Details** panel, type the sound cue name in the Audio dropdown search bar to surface the sound cue.
4. Select the sound cue from the list.
  
  This new sound cue is the audio that plays from this device. For the shooting gallery, the **Fairground_Spot_11** sound cue was selected.
5. Uncheck
  
  the **Play on Hit** option. Players will not interact with this device to hear the sound effects.
6. Set **Play Location** to **Local Player** so the sound is localized to the player’s location.
7. Set **Stereo Spread** to **2.0 m**, this way the audio plays equally on the left and right of the player avatar within 2 meters of the device.

### Bind the Audio Device

To make the Audio device play automatically without player interaction, the device needs to be bound to the event of another device.

1. Under **User Options - Functions**, click the **+** icon next to **Play** to open the Array element dropdown menu.
2. Type **Player** in the search bar to surface the Player Spawn Pad.
3. Select **Player Spawn Pad** from the dropdown menu. The Player Spawn Pad events are now available in the event dropdown.
4. Select **On Player Spawned** from the event dropdown menu.

When the player spawns onto the island, the sound cue plays right away.

## Wrapping It Up!

And there you go! You've created a mini-gallery shooting game using UEFN, Creative, and Verse!

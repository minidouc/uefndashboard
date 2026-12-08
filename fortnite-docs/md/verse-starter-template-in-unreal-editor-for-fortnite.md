---
title: "Verse Starter Template"
slug: "verse-starter-template-in-unreal-editor-for-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-starter-template-in-unreal-editor-for-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2026-03-27T21:00:05.855+00:00"
---

# Verse Starter Template

> Create a minigame where you control a NPC with commands using Verse.

Jump into the world of Verse with the **VKT - Verse Device Starter Games** template and play **Verse Commander**, a minigame where you solve puzzles by sending commands to your character.

Minigames are short, self-contained experiences that can act as companion pieces to your main game. They can be as simple as a series of button presses, or as complex as a full game mode. You can use minigames to better pace the gameplay, explore new mechanics and ideas, or just because they're fun! Minigames are often highly scalable, as working from a simple list of mechanics gives you a lot of room to create variety within each game.

*[Video: kaltura V_kPJsL0]*

This template tutorial walks you through the creation of Verse Commander, a minigame where you guide an  NPC character through a series of game boards to reach the end goal. You'll control the NPC using custom Verse commands, directly translating UI choices into character action.

Verse Commander shows how you can use Verse to manage your game, including:

- Sending data between Verse device and NPC Behavior scripts.
- Using a custom, dynamic in-game UI created and updated in Verse.
- Coordinating VFX and cinematics in Verse for visual feedback of the game state.
- And more!

> **NOTE**
> There's a lot of Verse code in this example, but it's spread over multiple files and classes and designed to be easy to customize and drop into your own experiences. Separating your code into different files based on their responsibilities and designing your code with scalability in mind will not only help you quickly iterate on your core gameplay but also make it easier for you to implement your minigame in multiple experiences.

## Getting Started

Before you can play the Verse Commander minigame, you'll need to do the following. Create a new project in UEFN from the **VKT - Verse Device Starter Games** template.

1. In the **Outliner**, search for the device **Verse Commander Minigame** and select the device to open its Details panel.
2. In its Details panel, select the **VerseTagMarkup** component to view its settings in the Details panel.
3. Under **Tags**, edit the **Tags** property and add the Verse tag **verse_commander_minigame_tag**.
4. Now launch the session and play the Verse Commander minigame!

> **NOTE**
> Check out [Gameplay Tags](https://dev.epicgames.com/documentation/en-us/uefn/gameplay-tags-in-verse) for more information on using tags in your project.

## Overview

Follow these steps to learn more about creating this minigame.

- [1. Creating the NPC Behavior](https://dev.epicgames.com/documentation/fortnite/verse-starter-01-creating-the-npc-behavior-in-unreal-editor-for-fortnite)
- [2. Defining Boards for the Game](https://dev.epicgames.com/documentation/fortnite/verse-starter-02-defining-boards-for-the-game-in-unreal-editor-for-fortnite)
- [3. Designing Levels](https://dev.epicgames.com/documentation/fortnite/verse-starter-03-designing-levels-for-in-unreal-editor-for-fortnite)
- [4. Representing Command Data](https://dev.epicgames.com/documentation/fortnite/verse-starter-04-representing-command-data-for-in-unreal-editor-for-fortnite)
- [5. Controlling the NPC with UI](https://dev.epicgames.com/documentation/fortnite/verse-starter-05-controlling-the-npc-with-ui-in-unreal-editor-for-fortnite)
- [6. Managing the Game Loop](https://dev.epicgames.com/documentation/fortnite/verse-starter-06-managing-the-game-loop-for-in-unreal-editor-for-fortnite)
- [7. Final Result](https://dev.epicgames.com/documentation/fortnite/verse-starter-07-final-result-in-unreal-editor-for-fortnite)

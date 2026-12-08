---
title: "1. Creating the NPC Behavior"
slug: "verse-starter-01-creating-the-npc-behavior-in-unreal-editor-for-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-starter-01-creating-the-npc-behavior-in-unreal-editor-for-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-03-14T00:00:08.387+00:00"
---

# 1. Creating the NPC Behavior

> Learn how to control the NPC through commands using Verse in the Verse Starter Template.

The character in this example uses a [Custom](https://dev.epicgames.com/documentation/fortnite/npc-types-in-unreal-editor-for-fortnite) type character definition, since they only need to move around, and don't need access to the guard or wildlife API. The character's behavior is driven by a custom Verse Behavior named `verse_commander_character`.

Guards are non-playable characters (NPCs) that can move along designated paths and can become hostile to attack enemy players. Wildlife are animals, like chicken and boar, that can also move along designated paths and attack enemy players.

To get started creating the custom NPC, create a new NPC Behavior named `vese_commander_character` using Verse Explorer. For info on creating your own custom NPC behaviors, see [Create Custom NPC Behavior](https://dev.epicgames.com/documentation/en-us/uefn/create-custom-npc-behavior-in-unreal-editor-for-fortnite).

The character needs to know and manage the following properties:

- **CommandWaitTime**: How long to wait between each command.
- **FocusTime**: How long to force focus on a target. Turning the character left or right is handled by using the character's `focus_interface` to force them to face a particular point to their left or right. Since focusing on a target doesn't complete unless interrupted, this is set to a very low number, just enough time for the character to turn to face a direction.
- **ReachRadius**: This is how close the character needs to get to their navigation target to consider having “reached” it.
- **VerseCommanderMinigame**: This is a reference to the **VerseCommanderMinigame** in the level, and lets the character listen for commands coming from it.
- **VFX and Arrow References**: These reference the different teleport in/teleport out VFX, as well as the Forward Arrow prop which makes it easier to see the character's orientation.
  
  Now that we've defined the character's properties, let's define their behaviors and the functions that drive them.

*[Video: kaltura V_kPJsL0]*

## Character Movement

The character in this game has the following behaviors:

- **Move Forward**: The **Forward** command moves the character forward 1 tile on the gameboard.
- **Turn Right** or **Turn Left**: The **Turn Right** and **Turn Left** commands make the character turn 90 degrees to face their right or left, respectively. This also needs to happen without moving the character from the tile they're standing on.
- **Reset**: When the **Reset** command is issued, the character teleports back to the starting position on the gameboard.
- **Await Commands**: Since the character's movement can't be controlled directly, they need to listen for commands coming from the **VerseCommanderMinigame** device in the level. After executing all of their commands, they'll stand still and await further commands.

The NPC in this template only has a few movement options, being able to move forward in the direction they're facing by one tile, turn right, or turn left. Each of these options is done through the `GetNavTarget()` function, which creates a new navigation target one `TileDistance` away for the character to use. This target is either to the character's local forward, right, or left depending on whether the given command is Forward, Right, or Left.

When the NPC receives the Execute signal, they iterate through the list of commands they receive and pass each of them to the `ExecuteCommand()` function. First, they get the `focus_interface` and `navigatable` interface for the character, then perform different actions based on the command. For each of Forward, Right, and Left, they call `GetNavTarget()` to find the new transform for the NPC to use. Then, they either navigate forward to the new transform using `NavigateTo()` from the `navigatable` interface or use the `focus_interface` to focus on the target to their right or left.

## Character VFX

When the character moves around the gameboard, an arrow prop shows their position and orientation to make visualizing the character from the top-down camera easier. This arrow needs to follow the character around and update as the character turns and moves. The `MoveArrow()` function updates the arrow's position to match the character's, copying their position and orientation. The `CreateArrow()` function spawns the arrow prop and does an initial call to `MoveArrow()` so you can see where the character is right from the start.

When the character spawns into the board, moves to a new board, or resets to the start of the board through the Reset command, a teleporting animation plays both for teleporting in and teleporting out. To create a teleporting effect, we first call `Hide()` on the character and the arrow, then play the TeleportOutVFX by moving the VFX spawner where the character is and enabling it. Once the teleporting out VFX finishes, we then need to teleport the character to their new position and play the TeleportInVFX at that location. When all that is done, we can then call `Show()` on the character and the arrow prop to show the character in the new position.

Teleporting the character is done with a helper function `MoveToTile()`, which takes the transform to move the character to and teleports them there. A small offset is added to the transform's Z value to prevent the character from clipping into the floor.

## Processing Commands

When the character is idle on the board, they need to sit and listen for the Execute signal to know what to do next. This happens in the `AwaitCommands()` function. This function has the [suspends](https://dev.epicgames.com/documentation/en-us/uefn/specifiers-and-attributes-in-verse#effectspecifiers) specifier so it can run asynchronously since the character needs to `Await()` the `ExecuteCommandsEvent`. Since commands come in as a tuple that contains an array of commands and the TileSize used for those commands, they each need to be processed in a `for` loop by calling `ExecuteCommand()`. As each command executes, we hide the forward arrow and only show it again when the command finishes executing. Once all commands are finished executing, we signal the Verse Commander Minigame that we're done with commands and are ready for more.

Instead of processing new commands, the character can also be reset back to the start of the current gameboard with the Reset button. Since resetting is immediate and doesn't use the command queue, the character needs to listen for it separately from the Execute signal. This happens in the` AwaitReset()` function, which waits for the `BoardResetEvent` to signal from the Verse Commander Minigame. When it does, it calls `PlayVFXAndMoveCharacter()` to move the character back to the starting position of the board.

## Running the Character Game Loop

Now that the different functions that process commands are set up, it's time to create the core game loop of the character. The character needs to continuously listen for the Execute signal to process a list of commands, or the Reset signal to reset back to the start of the board. Because waiting for the Execute signal and the Reset signal each need to happen asynchronously, and may occur multiple times per board, you need a separate helper function that handles looping through both. This is handled by the `CharacterCommandLoop()` function, which runs the main game loop for the character. In a race expression, it races between the `AwaitReset()` function and a loop that continuously calls `AwaitCommands()` to make sure the character is always listening for commands.

When the game begins, the character won't be present in the level until it spawns from the NPC Spawner. This means that when it spawns, it needs to find the Verse Commander Minigame in the level since it doesn't have a reference to it. It does this using `GetCreativeObjectsWithTag()` to find the object with the [Gameplay Tag](https://dev.epicgames.com/documentation/fortnite/verse-tags-in-fortnite) `verse_commander_minigame_tag`, and setting that as the `VerseCommanderMinigame`. When creating your own minigame experience, make sure to properly set your tags so characters in the level can find the objects they need to communicate with.

After finding the Verse Commander Minigame, the character needs to spawn the forward arrow that follows them around using `CreateArrow()`. To run the game loop, it needs to continuously loop the `CharacterCommandLoop()` function to restart it if a Reset signal occurs. This also needs to happen in a race expression against the `GameEndedEvent` from the Verse Commander Minigame, since if the game ends the character should immediately stop what they're doing.

## Next Step

We've defined a custom NPC that takes command data from a Verse device and uses it to move around a gameboard. You can find the full list of code to create the custom character in the final step [7. Final Result](https://dev.epicgames.com/documentation/fortnite/verse-starter-07-final-result-in-unreal-editor-for-fortnite).

In the next step, you'll learn how to create a board for the character to be able to move around on and solve its puzzle.

- [2. Defining Boards for the Game](https://dev.epicgames.com/documentation/fortnite/verse-starter-02-defining-boards-for-the-game-in-unreal-editor-for-fortnite)

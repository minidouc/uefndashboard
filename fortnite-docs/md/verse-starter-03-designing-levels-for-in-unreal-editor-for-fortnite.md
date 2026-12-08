---
title: "3. Designing Levels"
slug: "verse-starter-03-designing-levels-for-in-unreal-editor-for-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-starter-03-designing-levels-for-in-unreal-editor-for-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-02-21T08:02:05.624+00:00"
---

# 3. Designing Levels

> Learn how to design levels for a top-down camera and controlling a character through commands.

Each of the gameboards was designed with the top-down camera in mind. The size of the UI, coupled with needing to keep everything in frame and not have the NPC appear too small, limited the maximum size of each gameboard. This meant the boards had to be about 4 by 6 tiles in size. Since the top-down camera made it difficult to see the NPC's orientation given their small size on the screen, an arrow graphic appears around the NPC whenever it stops moving.

There are three things to keep in mind in designing the boards:

- Keep it compact
- Introduce new concepts one by one
- Make players think

Although the 4x6 area was limiting, working within those constraints made sure boards never got out of hand, and players felt like they had a quick sense of progression through the game. Players should be able to look at the board and figure out a solution quickly, but given the nature of command input, they also need to think through the steps in their heads before hitting the execute button. The five boards were designed to start simple and introduce one new concept per board before wrapping up with board 5 as the final test.

Although the boards in this example are relatively simple, the design leaves a great amount of room for variations. Boards with traps, teleporters, boards with different cameras, multi-level boards, etc. Each of these are different directions you could take this template on your own. Challenging yourself to work within limitations using a simple concept can often produce new ideas you never thought you'd try.

## Designing Around Limitations

Much of the movement code in this template was designed around the current limitations of AI Navigation. NPCs can't currently be directly controlled, and instead have to be given navigation targets using the `navigatable` interface. Although any position can be designated as a navigation target, ultimately, the decision of how to get there is up to the NPC.

AI Navigate the world using the [Navigation Mesh](https://dev.epicgames.com/documentation/en-us/fortnite-creative/navigation-mesh-in-fortnite-creative), which helps them make pathing decisions and designates where they can and cannot go. Sometimes these decisions may not align with what you want out of your gameplay experience, such as an AI trying to smash through a wall rather than jump over an obstacle.

Since the NPC in this template moves one tile at a time, keeping them aligned with the gameboard was very important. In most circumstances this wasn't a problem, however, since NPCs always try to take the shortest path to their destination, they often try to navigate around walls or barrier devices instead of sticking to the grid. Furthermore, barrier devices have different navigation mesh properties than walls, and NPCs would regularly walk into the barrier devices and continue trying to path through them rather than stopping. This necessitated the placement of numerous [AI Navigation Modification Devices](https://dev.epicgames.com/documentation/en-us/fortnite-creative/using-ai-navigation-modification-devices-in-fortnite-creative) throughout each level, blocking out the navigation mesh and creating “hallways” for the NPC to move through. Since AI definitely cannot navigate to these areas, this kept the NPC in line with the grid and prevented them from making unexpected navigation decisions such as trying to run through barriers or around walls.

Turning was also a problem. Currently, when given a navigation target directly to their right or left, NPCs will take a slightly curved path to align with the target, then move towards it. This was problematic since it meant the NPC often bumped into walls, or had difficulty navigating tight corners and would become misaligned with the game board after a few turns. Many movement abilities also had to be removed from the AI, such as the ability to jump or mantle Since those would allow them to get out of bounds.

## Next Step

We've created five levels for the character to progress through. In the next step, you'll define generic command data and the specific commands used by the character.

- [4. Representing Command Data](https://dev.epicgames.com/documentation/fortnite/verse-starter-04-representing-command-data-for-in-unreal-editor-for-fortnite)

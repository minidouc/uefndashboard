---
title: "2. Timer System"
slug: "verse-start-02-timer-system-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/verse-start-02-timer-system-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2025-10-16T21:00:06.778+00:00"
---

# 2. Timer System

> Build suspense by adding a countdown to the end of the game!

In this step, you will create a timer system in Verse that uses the [Timer](https://dev.epicgames.com/documentation/fortnite/using-timer-devices-in-fortnite-creative)and [End Game](https://dev.epicgames.com/documentation/fortnite/using-end-game-devices-in-fortnite-creative) devices. The timer will start when the player hits any target, and the game will end and display the scoreboard when it runs out.

> **NOTE**
> While you can end your game on a timer with Island Settings or with devices alone, using Verse increases your control over the game mechanics you use.

## Modify Your Island

1. Select the **Island Settings** device in the viewport or **Outliner** panel.
2. In the **Details** panel, set the following parameters:
  
  1. Uncheck **Stat to End**. This removes the original scoring end condition, which you will replace with the timer.
  2. Set **Game Score Display** Time to **10** seconds.
  3. Enable **First Scoreboard Column**, then set to **Score**.
3. Use the **Content Browser** to find the **Timer Device**, then drag it into the viewport.
4. In the **Details** panel, set **Visible During Game** to **Hidden**. This hides the timer object during the game, but the time still displays on the player's HUD while it is active.
5. Use the **Content Browser** to find the **End Game Device**, then drag it into the viewport.

## Write Verse Code

> **NOTE**
> This page guides you step by step through the code changes, but if you want to check your work, review the [Complete Code](https://dev.epicgames.com/documentation/fortnite/verse-start-02-timer-system-in-fortnite#complete-code) section for the final result.

1. Open the `shooting_range_manager_device.verse` file.
2. Add the following variables to store the new device references and a logic flag to track the timer's state.
  
  > **NOTE**
  > A **flag variable** refers to a variable in your code that exists to track if a certain condition has been met. `IsTimerStarted` is the flag here where **false** represents ‘no’, and **true** represents yes.
3. Add the `OnTimerSuccess` callback method, which will be called when the timer runs out to end the game.
  
  > **NOTE**
  > The **OnTimerSuccess** method receives an optional agent parameter, which is the agent that activated the timer, if any. The End Game device requires a non-option agent parameter to activate, so the optional agent is converted to non-optional in the `if` statement. See option for more information on option types.
4. Add the **StartTimer** method that sets up the timer's subscription to the **OnTimerSuccess** callback and starts the timer.
5. Modify the **AdjustScore** method to start the timer. This gives the player a moment to ready their first shot to begin the game.
6. Save and build your Verse code.

## Complete Code

## Bring It Together

1. Select the **shooting_range_manager_devic****e** in the viewport or **Outliner** panel.
2. In the **Details panel**, set the following parameters:
  
  1. Set **Timer** to the Timer device.
  2. Set **EndGame** to the End Game device.
3. Push your changes and playtest your island.
  
  1. Verify the timer starts when shooting any target.
  2. Verify that once the timer runs out, the game ends and displays the scoreboard.

## Ready for More?

- [3. Bonus Time Target](https://dev.epicgames.com/documentation/fortnite/verse-start-03-bonus-time-target-in-fortnite)

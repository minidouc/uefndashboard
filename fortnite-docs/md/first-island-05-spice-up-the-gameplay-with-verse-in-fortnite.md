---
title: "5. Spice Up the Gameplay with Verse"
slug: "first-island-05-spice-up-the-gameplay-with-verse-in-fortnite"
url: "https://dev.epicgames.com/documentation/fortnite/first-island-05-spice-up-the-gameplay-with-verse-in-fortnite?lang=en-us"
locale: "en-us"
updated_at: "2026-01-07T20:00:23.215+00:00"
---

# 5. Spice Up the Gameplay with Verse

> Get a painless introduction to Verse that requires no previous programming experience!

**Verse **is a programming language that works with UEFN. This page covers the basics for quickly adding Verse into your projects, providing a foundation for programmers both new and experienced to get a feel for what can be done with the language.

The target devices you created earlier in this tutorial cannot be knocked down with a single hit, so you're going to learn how to use Verse to make them do exactly that!

## Create a New Verse Device

You're going to create a Verse device and place it on your island.

Think of this as a device that will tell other devices what to do based on your instructions. Another way of putting it is that you're going to make a Verse program that reprograms an existing device in UEFN!

1. On the **menu bar**, select **Verse** > **Verse Explorer**.
2. In the **Verse Explorer**, right-click on your project and select **Add new Verse file to project**.
  
  This opens the **Create Verse Script** window.
3. In the **Create Verse Script** window, select the **Verse Device** template.
4. Rename the device as **shooting_range_manager_device** at the bottom of the window, then click **Create**.
  
  You will find the **shooting_range_manager_device** in the **Content Browser** under the project name, or use the search box to find the device.
5. On the **menu bar**, select **Verse **> **Build Verse Code**.
  
  > **NOTE**
  > When working with code for a Verse device, you have to **build** (also called **compiling**) the device before you can use it. This means letting Verse put it into a format that you can run as a game or a part of a game. The Verse device will not show up in your Content Browser or the Outliner until it has been built.
6. You will find the shooting_range_manager_device in the Content Browser under the project name, or use the search box to find the device.
7. Drag the device into the viewport.
8. In the **Details** panel under **User Options**, uncheck **Visible in Game** to hide the device while the game is running.

## Set Up the Good Targets

Remember the **good targets** from [3. Build a Shooting Gallery](https://dev.epicgames.com/documentation/fortnite/first-island-03-build-a-shooting-gallery-in-fortnite)?

You're going to set up the good targets using your Verse device so that they pop down on a single hit.

1. In the **Verse Explorer**, double-click the `shooting_range_manager_device.verse` to open the Verse file.
2. Delete all of the code in the file then copy the code below and paste it where the old code was.
  
  In Verse, a **variable** is information in the program that can change while the program is running.
  
  When a variable is **editable**, this means that the code is **exposed** in UEFN, which in turn means that it can be changed from within UEFN without needing to rebuild your Verse code every time.
  
  The code you just added to the Verse device makes three variables (GoodTarget1, GoodTarget2, and GoodTarget3) that are of the type `shooting_range_track_device`. These will represent the targets the player will score points by hitting. By making these `@editable`, you can now set their values in the **Details** panel however you like without having to keep changing your Verse code. This code will still need to be compiled, because it's the first time you're adding it.
3. With the Details panel of your **shooting_range_manager_device** open, from the viewport, select the **shooting_range_manager_device**.
4. Compile your code.
5. In the **Details **panel, set the value for each good target to a different Target Dummy Track device.
6. Starting at `<# --- New Code Start --- #>` in the code block below, copy and paste the following code into the Verse file. This snippet makes a good target pop down when hit.
  
  The event subscriptions link the target's `HitEvent` and the callback defined for that target.
7. Compile your code after pasting.

> **TIP**
> Whenever you see a line in a code block that starts with **`#` or** `<# and ends with #>`, these are called **code comments**.
> 
> Code Comments are not part of the program. They are comments written by the programmer to provide information to other programmers, or to remind themselves why they did something the way they did.
> 
> For more information about code comments, see the [Code Comments](https://dev.epicgames.com/documentation/en-us/uefn/verse-language-quick-reference#:~:text=4%20lines%20long)-,Code%20Comments,-A%20code%20comment) section of the Verse Language Quick Reference.

## Set Up the Bad Targets

Your bad targets are the **Target Dummy** devices, customized as **Teddy Bears**. This time, you'll add them to your Verse device so that they'll pop down with a single hit, but make it so that the player loses points with each hit instead of gaining points.

1. Add the following code to create three `shooting_range_target_device` variables to store references to the bad targets.
2. Compile your code.
3. Select the **shooting_range_manager_device** in the viewport.
4. In the **Details** panel, set the value for each bad target to a different Target Dummy device.
5. Add the following code to pop down the bad targets when hit.

## Set Up Scoring

Before you can use Verse to customize a device, you have to add the device you want to customize.

> **NOTE**
> You can set up scoring using only Fortnite devices, but it is easier to do this in Verse, and you can do it with fewer devices.

### Add a Scoring Device

Even though you will be setting up two types of scoring (adding points and subtracting points), by using Verse, you only need one scoring device to do it all.

1. From the **Content Browser**, type **Score Manager** in the search bar to find the Score Manager device.
2. Drag the **Score Manager** device into the viewport. The Score Manager user options should be open in the **Details** panel.
3. From the **Details** panel, modify the following options:

### Customize the Scoring Device with Verse

Now you can add the Score Manager to your Verse device and adjust the player's score based on the targets hit.

1. Add the following code to create variables for a storing reference to the score manager and score values. You can change default score values by changing the assigned values or override the default by changing the values in the **Details** panel.
2. Compile your code.
3. Select the **shooting_range_manager_device** in the viewport.
4. In the **Details **panel of the **shooting_range_manager_device**, set **ScoreManager** to the Score Manager device.
5. Add the following code to update the player's score when hitting good and bad targets.
6. Compile your code.
7. Select **Verse** >** Build Verse Code** from the **Menu Bar**.
  
  > **NOTE**
  > If you keep your Fortnite session open, click Push Changes to the live edit so it receives the updates you made with Verse. You may also have to end and restart a game to see the changes come through properly.
8. Playtest your changes in your Fortnite session to make sure that:
  
  1. Your score increases when hitting a good target. (Open the scoreboard while playing by pressing the **M** key.)
  2. Your score decreases when you hit a bad target.
  3. You can knock targets down with one hit.

*[Video: kaltura V_0q0PUC]*

## Next Up

- [6. Use Props to Set a Theme](https://dev.epicgames.com/documentation/fortnite/first-island-06-use-props-to-set-a-theme-in-fortnite)

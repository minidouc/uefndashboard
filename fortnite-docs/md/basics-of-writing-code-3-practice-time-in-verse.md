---
title: "Lesson 3: Practice Time!"
slug: "basics-of-writing-code-3-practice-time-in-verse"
url: "https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-3-practice-time-in-verse?lang=en-us"
locale: "en-us"
updated_at: "2025-03-13T00:00:10.704+00:00"
---

# Lesson 3: Practice Time!

> Practice working with constants and variables.

Let’s say you’re making a game with magic potions. Potions have different effects — they can heal players or hurt them. You would want to declare and initialize some constants and variables to store player health, and the amount of damage or healing caused by a potion.

But which should be constants, and which should be variables?

> **NOTE**
> The variables and constants you're changing here won’t affect your Fortnite character's health, but you will learn how to do exactly that in a later lesson!

The player’s health will change during the game depending on what potions they use. When you think **change**, think **variable**.

On the other hand, it doesn’t make much sense to change the amount of damage or healing the potions do during the game, so those should be declared as **constants**.

1. If you write code to change the `PlayerHealth` variable now, you won’t be able to tell if it worked unless you print something to the log. To help with that, declare and initialize the string constant and string variable below. Remember to add the space between the end of the text and the last `"`.
2. Now you’re ready to change the player’s health. To change a variable’s value, you have to use the `set` keyword at the beginning of the expression. The `PotionDamageAmount` should be subtracted from `PlayerHealth`, so use the `-` operator.
3. After `PlayerHealth` changes, you want to see the proof! To do that, make the calls to `Print()` shown below.
  
  It may seem like you are trying to do math with your strings but you are actually **combining** with the `+` operator. This is called **concatenation**. The `ToString()` function creates a `string` version of your `float` variable and constant so they can be used by `Print()`.
4. Run this code now and you should see two new lines printed:
  
  - `The Player was damaged 20.0`
  - `Player health now 80.00`

Now on your own, try to do the same thing for `PotionHealAmount`.

1. Change `PlayerHealth` using the correct **keyword** and **operator**.
2. You’ll also need to change the `EffectOnPlayerText` variable so that it makes sense when printed.
3. Finally, you’ll need to print out how the player’s health was affected, and their current health. Try this by yourself first, but if you need help, look at the code below.

## Complete Script

## Next Lesson

- [Lesson 4: Writing Simple Code](https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-4-writing-simple-code-in-verse)

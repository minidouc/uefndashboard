---
title: "Lesson 8: Practice Time!"
slug: "basics-of-writing-code-8-practice-time-in-verse"
url: "https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-8-practice-time-in-verse?lang=en-us"
locale: "en-us"
updated_at: "2025-03-25T14:41:36.383+00:00"
---

# Lesson 8: Practice Time!

> Practice setting parameters and arguments for functions.

In the [previous exercise](https://dev.epicgames.com/documentation/en-us/uefn/basics-of-writing-code-7-practice-time-in-verse), you created a good starting point for `CalculateDamage()`, but the function body contains constants and variables that would work better as parameters. As a reminder, here’s how the function looks now:

Your updated version of the function will take three parameters:

- `PlayerHealth`: The player’s current health
- `DesiredDamageAmount`: The maximum amount of damage that could be done to the player
- `MinHealth`: The health the player should have if `DesiredDamageAmount` would reduce their health to `0.0` or less.

Update the function to match the following:

Great! Your function now calculates the damage your player should take when given three parameters, instead of using variables and constants declared within the function.

At this point, you may be seeing a **red squiggle** under the `()` in your call to `CalculateDamage()` in `HurtPlayer()`. This is because you have updated the declaration of `CalculateDamage()` to require 3 parameters, but you are not passing any arguments in your call to `CalculateDamage()`. You’ll fix that in the next few steps.

1. Before you can pass an argument for `PlayerHealth` to `CalculateDamage()`, you have to know what the character’s health is. For that you will use the `GetHealth()` method. You will call it the same way as `Damage()` and `Heal()` but it will return a value that you need to save within your `HurtPlayer()` function.
2. For the second parameter in `CalculateDamage()`, you’re going to need a parameter from `HurtPlayer()`. You will create that parameter now. Add a `float` parameter called `DamageAmount`. `HurtPlayer()` should now look like this:
3. You now have all three arguments ready to add to `CalculateDamage()`.
  
  - `MyCharacterHealth` for the parameter `PlayerHealth`
  - `DamageAmount` for the parameter `DesiredDamageAmount`
  - `1.0` for the parameter `MinHealth`

`HurtPlayer()` should look like the following, and you shouldn’t have any more errors:

Call `HurtPlayer()` a few times to see the different effects it has, depending on the player’s health.

What about the `HealPlayer()` function? Can you think of ways to update it now that you know how to use parameters?

There’s one more method that might be useful. It’s named `SetMaxHealth()`, and it’s called the same way as `Damage()`, `Heal()`, and `GetHealth()`. See if you can use `SetMaxHealth()` and everything else you know about parameters and functions to update the `HealPlayer()` function. Think about what might be interesting or fun for the player.

## Complete Script

## Next Lesson

- [Lesson 9: Failure and Control Flow](https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-9-failure-and-control-flow-in-verse)

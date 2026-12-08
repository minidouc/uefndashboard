---
title: "Lesson 7: Practice Time!"
slug: "basics-of-writing-code-7-practice-time-in-verse"
url: "https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-7-practice-time-in-verse?lang=en-us"
locale: "en-us"
updated_at: "2025-03-13T00:00:10.736+00:00"
---

# Lesson 7: Practice Time!

> Practice writing functions that return a result.

Your `HurtPlayer()` function is working, but since you’re passing a literal value to the `Damage()` method, that value can only change when you manually change the code. In this exercise, you’re going to make your `HurtPlayer()` function more flexible with the return value from another function that you will create.

In [Lesson 4: Practice Time](https://dev.epicgames.com/documentation/en-us/uefn/basics-of-writing-code-4-practice-time-in-verse), you used conditionals to calculate how much damage or healing should be done by potions, depending on the player’s health. You're going to bring some of that code back in a function called `CalculateDamage()`. It will return a value of type `float`. You will store that value in a constant that you will then pass to the `Damage()` method.

1. Create a function named `CalculateDamage()`. Within the function, declare two constants of type `float`: `MinHealth`, and `PotionDamageAmount`. Declare one variable of type `float` called `PlayerHealth`.
2. Create an `if` … `else if` … `else` expression that returns one of three values:
  
  - `PotionDamageAmount`, if `PlayerHealth` is greater than `PotionDamageAmount`
  - `PlayerHealth` - `MinHealth`, if `PlayerHealth` is less than `PotionDamageAmount` but greater than `MinHealth`
  - `PlayerHealth`, if `PlayerHealth` is less than or equal to `MinHealth`
  
  The effect of this code is that it will give the player a second chance if they drink a potion that would normally eliminate them.
3. Now that you have made a function that returns a useful result, you need to store that result. Declare a constant `float` called `DamageToDo`, and initialize it with the return value of `CalculateDamage()`. Add this to your `HurtPlayer()` function.
4. Finally, time to use the result! Pass `DamageToDo` as an argument to `Damage()`. Add a `Print()` so you can see exactly what `CalculateDamage()` is returning.

Now instead of your call to the `Damage()` method using a literal value, it uses the value returned from `CalculateDamage()`. You should have already written the call to `HurtPlayer()` from a previous exercise, but don’t forget to check.

## Complete Script

On your own, try to create a function similar to `CalculateDamage()` that returns a result that would be useful for `HealPlayer()`. If you get stuck, check the [Lesson 4 Practice Time](learn-code-basics-4-practice-time-in-verse) for some ideas.

## Next Lesson

- [Lesson 8: How Input, Parameters, and Arguments Work](https://dev.epicgames.com/documentation/fortnite/basics-of-writing-code-8-how-input-parameters-and-arguments-work-in-verse)

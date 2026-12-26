# LESSON 2: Decisions (if) and repetition (while)
# Project: guess the secret number.

import random  # a module that comes with Python

secret = random.randint(1, 20)
attempts = 0
guess = None  # None means "no value yet"

print("I'm thinking of a number from 1 to 20.")

# The indented lines repeat for as long as the condition is true.
# != means "is not equal to".
while guess != secret:
    guess = int(input("Your guess: "))
    attempts += 1  # short for: attempts = attempts + 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print(f"Correct! You took {attempts} attempts.")

# YOUR TURN
# 1. Change the range to 1-100.
# 2. End the game after 7 attempts. Hint: "break" leaves a loop early.

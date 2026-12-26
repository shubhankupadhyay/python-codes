# LESSON 1: Variables, input and maths
# Project: split a restaurant bill between friends.

# A variable is a name for a value. input() always gives back text,
# so we convert it: float() for decimals, int() for whole numbers.
bill = float(input("Total bill amount: "))
tip_percent = float(input("Tip percent (e.g. 10): "))
people = int(input("How many people? "))

tip = bill * tip_percent / 100
total = bill + tip
share = total / people

# An f-string puts values inside text. :.2f means "2 decimal places".
print(f"Tip:         {tip:.2f}")
print(f"Total:       {total:.2f}")
print(f"Each person: {share:.2f}")

# YOUR TURN
# 1. Ask for the restaurant's name and print it above the results.
# 2. Type "abc" as the bill. Read the last line of the error: what does it say?

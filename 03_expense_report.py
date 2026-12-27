# LESSON 3: Lists, dictionaries and for loops
# Project: find out where your money went.

# A list [] holds many items in order.
# A dictionary {} stores values under names, called keys.
expenses = [
    {"item": "Groceries", "category": "Food", "amount": 1200},
    {"item": "Bus pass", "category": "Travel", "amount": 500},
    {"item": "Pizza", "category": "Food", "amount": 450},
    {"item": "Movie", "category": "Fun", "amount": 300},
]
expenses.append({"item": "Concert Ticket", "category": "Entertainment", "amount": 800}) 
expenses.append({"item": "Coffee", "category": "Food", "amount": 150})  


total = 0
by_category = {}

# A for loop runs once for each item in the list.
for expense in expenses:
    amount = expense["amount"]
    category = expense["category"]
    total += amount
    # .get(category, 0) means "the value so far, or 0 if there is none"
    by_category[category] = by_category.get(category, 0) + amount

print(f"Total spent: {total}")
for category, amount in by_category.items():
    percent = amount / total * 100
    # :<10 pads the text to 10 characters so the columns line up
    print(f"{category:<10} {amount:>6} ({percent:.0f}%)")

# YOUR TURN
# 1. Add two expenses of your own, one in a new category.
# 2. Print the single most expensive item.
max_expen= max(expenses, key=lambda x: x["amount"])
print(f"Most expensive item: {max_expen['item']} - ${max_expen['amount']}")
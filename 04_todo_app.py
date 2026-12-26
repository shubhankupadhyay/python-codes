# LESSON 4: Functions, files and handling errors
# Project: a to-do list that remembers your tasks after you close it.

import json
from pathlib import Path

# Keep the data file next to this script.
TODO_FILE = Path(__file__).with_name("todo.json")


# A function is a reusable block of code. "return" hands back a result.
def load_tasks():
    if TODO_FILE.exists():
        return json.loads(TODO_FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    TODO_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    # enumerate gives us a number along with each item
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def remove_task(tasks):
    # try/except deals with bad input instead of crashing.
    try:
        number = int(input("Task number: "))
    except ValueError:
        print("Please type a number.")
        return

    if 1 <= number <= len(tasks):
        # Python counts from 0, so task 1 is at position 0.
        removed = tasks.pop(number - 1)
        save_tasks(tasks)
        print(f"Done: {removed}")
    else:
        print("There is no task with that number.")


tasks = load_tasks()

while True:
    choice = input("\n[s]how, [a]dd, [d]one, [q]uit: , [c]lear: ").strip().lower()
    if choice == "s":
        show_tasks(tasks)
    elif choice == "a":
        addTask = input("New task: ")
        if(addTask.strip() == ""):
            print("Cannot add an empty task.")
            continue
        tasks.append(addTask)
        save_tasks(tasks)
    elif choice == "d":
        remove_task(tasks)
    elif choice == "q":
        break
    elif choice == "c":
        tasks.clear()
        save_tasks(tasks)
        print("All tasks cleared.")
    else:
        print("Please choose s, a, d or q.")

# YOUR TURN
# 1. Refuse to add an empty task.
# 2. Add a [c]lear option that removes every task.

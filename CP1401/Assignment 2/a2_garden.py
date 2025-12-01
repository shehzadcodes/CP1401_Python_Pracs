"""

CP1401 2025-3 Assignment 2
Market Garden Simulator
Student Name: Shehzad Rashid Chowdhury
Date started: 24/11/2025

Pseudocode:

MAIN:

display welcome and instructions (using constants for max rain and low-rain threshold)
choice = "Would you like to load your plants from plants.txt (y/n)?"
if yes:
    open file "plants.txt"
    if file exists:
        read lines, strip newline, title-case each line, add to plants list
        display "loaded" and show starting plants
    else:
        display message and start with default plants
else:
    start with default plants list = ["Parsley", "Sage", "Rosemary", "Thyme"]

days = 0
food = 0

loop until choice made 'Q' or 'q'
    print line: "After {days} days, you have {len(plants)} plants and your total food is {food}."
    present menu:
        (W)ait
        (D)isplay plants
        (A)dd new plant
        (Q)uit
    get choice .lower()
    if choice is 'w':
        call simulate_day(plants) -> returns (rainfall, produced_food, death_message_or_none)
        increment of days by 1
        add produced_food to food
        if death_message not none: display
        display per-plant production line
    elif choice is 'd':
        display plants (comma separated, trailing comma allowed)
    elif choice is 'a':
        run add_new_plant(plants, food) which:
            -ask for plant name, validates non-empty
            -title-cases name
            -if already in plants, inform and ask again
            -cost = length of name
            -if food < cost: display can't afford message
            -else add plant to plants and subtract cost from food
    elif choice is 'q':
        break
    else:
        display "Invalid choice"

display "You finished with no plants" if list is empty
display final summary lines
choice "Would you like to save your plants to plant.txt (y/n)
if yes:
    open file and write each plant name on its own line
    display "Saved"
display goodbye

simulate_day:

def simulate_day(plants):

    rainfall = random.randint(0, MAX_RAINFALL)

    if rainfall < LOW_RAIN_THRESHOLD AND plants is not empty:
        dead_index = random.randrange(len(plants))
        dead_name = plants.pop(dead_index)
        death_message = f"Sadly, your {dead_name} plant has died"
    else:
        death_message = None

    per_plant_productions = empty list
    total_food = 0

    for each plant_name in plants:
        name_length = len(plant_name)

        lower = rainfall // 3
        upper rainfall

        if upper < lower:
            random_percent_value = upper
        else:
            random_percent_value = random.randint(lower, upper)

        percent = random_percent_value / MAX_RAINFALL
        food_produced = int(percent * name_length)
        per_plant_productions.append(food_produced)
        total_food += food_produced

return rainfall, total_food, death_message, per_plant_productions

"""

MAX_RAINFALL = 128
LOW_RAIN_THRESHOLD = 32
DEFAULT_PLANTS = ["Parsley", "Sage", "Rosemary", "Thyme"]

import random

def main():
    """ Main Program"""
    print("Welcome to the Plant Simulator!")
    print("Plants cost and generate food according to their name length (e.g., Sage plants cost 4).\nYou can buy new plants with the food that your garden generates.\nYou get up to 128 mm of rain per day. Not all plants can survive with less than 32.\nEnjoy :)")
    print(f"Max rainfall = {MAX_RAINFALL}, low-rain threshold = {LOW_RAIN_THRESHOLD}")
    print()

    plants = []

    choice = input("Would you like to load your plants from plants.txt? (Y/n)").strip().lower()
    if choice == "" or choice == "y":
        try:
            with open(f"plants.txt", "r") as f:
                for line in f:
                    name = line.strip().title()
                    if name:
                        plants.append(name)
            print("Loaded.")
            print("Starting plants:", ", ".join(plants))
        except FileNotFoundError:
            print("plants.txt not found. Starting with default plants.")
            plants = DEFAULT_PLANTS.copy()
    else:
        plants = DEFAULT_PLANTS.copy()

    days = 0
    food = 0
    choice = ""
    while choice != "q":
        print(f"\nAfter {days} days, you have {len(plants)} plants and your total food is {food}.")
        print("(W)ait")
        print("(D)isplay plants")
        print("(A)dd new plant")
        print("(Q)uit")

        choice = input("Choose: ").strip().lower()
        if choice == "w":
            rainfall, produced, death_message, per_plant = simulate_day(plants)
            days += 1
            food += produced

            print(f"Rainfall: {rainfall}mm")
            if death_message:
                print(death_message)

            print("Food produced this day:", produced)
            for i, plant in enumerate(plants):
                print(f"{plant} produced {per_plant[i]}, ", end = "")
            print()

        elif choice == "d":
            display_plants(plants)

        elif choice == "a":
            food = add_new_plant(plants, food)

        elif choice == "q":
            break

        else:
            print("Invalid choice")

    print("\n-----FINAL SUMMARY-----")
    if plants:
        print("You finished with these plants:")
        display_plants(plants)
    else:
        print("You finished with no plants")

    print(f"After {days} days, you have {len(plants)} plants and your total food is {food}.")

    save = input("Would you like to save your plants to plants.txt (Y/n)").strip().lower()
    if save == "" or save == "y":
        with open("plants.txt", "w") as f:
            for plant in plants:
                f.write(plant + "\n")
            print("Saved.")
        print("Goodbye!")

def display_plants(plants):
    """Displaying all plants in list"""
    if not plants:
        print("No plants")
        return
    print(", ".join(plants))

def get_valid_plant_name(plants):
    """Getting user input for a plant name"""
    while True:
        name = input("Enter new plant name: ").strip()
        if name == "":
            print("Plant name cannot be empty.")
            continue

        name = name.title()
        if name in plants:
            print("You already have that plant.")
            continue
        return name

def add_new_plant(plants, food):
    """Adding a new plant and updating it"""
    name = get_valid_plant_name(plants)
    cost = len(name)
    if food < cost:
        print(f"You can't afford {name}. It costs {cost} food.")
        return food

    plants.append(name)
    food -= cost
    print(f"{name} added! It cost you {cost} food.")
    return food

def simulate_day(plants):
    """Simulating a day of rainfall, plant death and food production"""
    rainfall = random.randint(0, MAX_RAINFALL)
    death_message = None
    if rainfall < LOW_RAIN_THRESHOLD and plants:
        dead_index = random.randrange(len(plants))
        dead_name = plants.pop(dead_index)
        death_message = f"Sadly, your {dead_name} plant has died."

    total_food = 0
    per_plant = []

    for plant in plants:
        name_len = len(plant)
        lower = rainfall // 3
        upper = rainfall
        if upper < lower:
            percent_val = upper
        else:
            percent_val = random.randint(lower, upper)

        percent = percent_val / MAX_RAINFALL
        food = int(percent * name_len)

        per_plant.append(food)
        total_food += food
    return rainfall, total_food, death_message, per_plant


main()

# Pseudocode:
#
# function main
#   print welcome message
#   current_coffee = None
#
#   repeat
#       print menu options
#       get choice from user
#       convert choice to uppercase
#
#       if choice == "O" then
#           current_coffee = get_valid_order()
#           call make_coffee(current_coffee)
#       else if choice == "D" then
#           if current_coffee is none then
#               print "no offense"
#           else
#               print "drinking current_coffee"
#           end if
#       else if choice == "R" then
#           current_coffee = random coffee from valid list
#           call make_coffee(current_coffee)
#       else if choice == "Q" then
#           display goodbye message
#       else
#           display invalid option
#       end if
#   until choice == "Q"
# end function
#
#
# function get_valid_order
#   print list fo valid coffees
#
#   loop
#       get input from user
#       format input as title-case
#
#       if input is in valid coffee list then
#           return input
#       else
#           print "Invalid order"
#       end if
#   end loop
# end function
#
#
# function make_coffee(coffee_name)
#   print "How to make coffee_name
#
#   call grind_beans
#   call pour_shot
#
#   if coffee_name == "Long Black" then
#       call add_hot_water
#   else if coffe_name == "Flat White" then
#       call steam_milk
#   else if coffee_name == "Babyccino" then
#       call steam_milk
#   end if
# end function
#
#
# function grind_beans
#   print steps for grinding beans
# end function
#
#
# function pour_shot
#   print step for pouring espresso shot
# end function
#
#
# function add_hot_water
#   print step for adding hot water
# end function
#
# function steam_milk
#   print all steps for steaming milk
# end function

import random

VALID_COFFEES = ["Flat White", "Expresso", "Long Black", "Babyccino"]

def grind_beans():
    print("- Insert portafilter into grinder")
    print("- Press grind button to grind beans into portafilter")
    print("- Distribute grounds")
    print("- Tamp grounds")
    print("- Insert full portafilter into group head")

def pour_shot():
    print("- Press shot button to pour espresso into cup")

def add_hot_water():
    print("- Add hot water to cup")

def steam_milk():
    print("- Fill jug with milk")
    print("- Steam milk until nice microfoam formed and milk upto the temperature")
    print("- Swirl milk gently in jug")
    print("- Pour milk into cup... carefully, artistically :)")

def make_coffee(coffee_name):
    print(f"Here's how to make a/n {coffee_name}: ")
    grind_beans()
    pour_shot()

    if coffee_name == "Long Black":
        add_hot_water()
    elif coffee_name == "Flat White":
        steam_milk()
    elif coffee_name == "Babyccino":
        steam_milk()

def get_valid_order():
    print("Please choose form: ")
    print(" - ".join(VALID_COFFEES), "- ?", sep="")

    while True:
        order = input ("? ").strip().title()
        if order in VALID_COFFEES:
            return order
        print("Invalid order")

def main():
    print("Welcome to the IT@JCU Coffee Shop")

    current_coffee = None
    choice = ""

    while choice != "Q":
        print("(O)rder - (D)rink - (R)andom choice - (Q)uit")
        choice = input(">>> ").upper()

        if choice == "O":
            current_coffee = get_valid_order()
            make_coffee(current_coffee)
        elif choice == "D":
            if current_coffee is None:
                print("Oh... where's my coffee?")
            else:
                print(f"Mmmm, nice {current_coffee}")
        elif choice == "R":
            current_coffee = random.choice(VALID_COFFEES)
            make_coffee(current_coffee)
        elif choice == "Q":
            print("Thanks for drinking coffee")
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()








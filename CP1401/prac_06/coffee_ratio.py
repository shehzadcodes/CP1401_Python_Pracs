#1. Coffee Brew Ratio
#Pseudocode:
"""
get dose
get brew_yield
ratio = brew_yield / dose

if ratio < 2
    style = "ristretto"
elif ratio < 3
    style = "normale"
else:
    style = "lungo"

display style
"""

def main():
    dose = get_valid_number("Dose (g): ", 0, 100)
    brew_yield = get_valid_number("Brew Yield: ", 0, 200)

    ratio = brew_yield / dose
    style = determine_coffee_style (ratio)
    print(f"1:{ratio:.1f} is considered {style}")

def determine_coffee_style (ratio):
    if ratio < 2:
        return "ristretto"
    if ratio < 3:
        return "normale"
    return "lungo"

def get_valid_number(prompt, low, high):
    number = float(input(prompt))
    while number < low or number > high:
        print("Invalid input")
        number = float(input(prompt))
    return number

def check_coffee():
    style = determine_coffee_style(1)
    print(style)
    style = determine_coffee_style(2)
    print(style)
    style = determine_coffee_style(13.5)
    print(style)

main()


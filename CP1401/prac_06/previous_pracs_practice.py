#A

def main():
    dose = get_valid_number("Dose (g): ", 0 , 100)
    brew_yield = get_valid_number("Brew Yield: ", 0 , 200)

    ratio = calculate_ratio(dose, brew_yield)
    style = determine_coffee_style(ratio)

    print(f"1:{ratio:.1f} is considered {style}")

def calculate_ratio(dose, brew_yield):
    return brew_yield / dose

def determine_coffee_style(ratio):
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

def test_calculate_ratio():
    print("Testing calculate_ratio..")

    expected = 2.0
    actual = calculate_ratio(18, 36)
    print(f"Expected: {expected}, got {actual}")

    expected = 2.0
    actual = calculate_ratio(20, 40)
    print(f"Expected: {expected}, got {actual}")

    expected = 1.0
    actual = calculate_ratio(15, 15)
    print(f"Expected: {expected}, got {actual}")

def check_coffee():
    print("Testing determine_coffee_style..")

    print(f"1 should be ristretto, got {determine_coffee_style(1)}")
    print(f"2 should be normal, got {determine_coffee_style(2)}")
    print(f"13.5 should be lungo, got {determine_coffee_style(13.5)}")

test_calculate_ratio()
check_coffee()
main()

#B

import random

def main():
    print("Random Coffee Brew")
    dose = get_valid_number("Dose (g): ", 0 , 100)
    brew_yield = random.randint(10,60)

    ratio = calculate_ratio(dose, brew_yield)
    style = determine_coffee_style(ratio)

    print(f"Random yield: {brew_yield:.1f}g")
    print(f"1:{ratio:.1f} is considered {style}")

def calculate_ratio(dose, brew_yield):
    return brew_yield / dose

def determine_coffee_style(ratio):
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
main()

#C

def print_reversed_words(word1, word2):
    print(word2, word1)

def main():
    print_reversed_words("hi", "ho")
    print_reversed_words("it", "do")

main()

#Extension i

import random

def main():
    print("Random Coffee Brew")
    dose = get_valid_number("Dose (g): ", 0 , 100)
    brew_yield = random.randint(10,60)

    ratio = calculate_ratio(dose, brew_yield)
    style = determine_coffee_style(ratio)

    print(f"Random yield: {brew_yield:.1f}g")
    print(f"1:{ratio:.1f} is considered {style}")

def calculate_ratio(dose, brew_yield):
    return brew_yield / dose

def determine_coffee_style(ratio):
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

def test_coffee_styles_with_loop():
    test_ratios = [0.5, 1.5, 2.5, 3.5, 4.5]

    for ratio in test_ratios:
        style = determine_coffee_style(ratio)
        print(f"1:{ratio:.1f} is considered {style}")

test_coffee_styles_with_loop()
main()

#Extension ii

def main():
    print("Steak Cooking TIme Program")
    minutes = get_valid_number("Enter cooking time in minutes: ", 0 , 8)

    style = determine_steak_style(minutes)
    print(f"{minutes} minute (s) is {style}")

def determine_steak_style(minutes):
    if minutes <= 2:
        return "rare"
    if minutes <= 5:
        return "medium"
    if minutes <= 8:
        return "well-done"
    else:
        return "burnt"

def get_valid_number(prompt, low, high):
    number = float(input(prompt))
    while number < low or number > high:
        print("Invalid input")
        number = float(input(prompt))
    return number

main()

#Extension iii

TAX_RATE_LOW = 0.05
TAX_RATE_MID = 0.02
TAX_RATE_HIGH = 0.1

TAX_THRESHOLD_LOW = 100
TAX_THRESHOLD_MID = 500
TAX_THRESHOLD_HIGH = 1000

def main():
    print("Python Party Tax Program - Where Tax is a Party")
    income = get_valid_number("Enter income: ", 0 , 100000)
    total_tax, take_home_pay = calculate_tax(income)

    print(f"Total tax: ${total_tax:.2f}")
    print(f"Take home pay: ${take_home_pay:.2f}")

def calculate_tax(income):
    if income < TAX_THRESHOLD_LOW:
        total_tax = 0
    elif income < TAX_THRESHOLD_MID:
        total_tax = income * TAX_RATE_MID
    elif income <= TAX_THRESHOLD_HIGH:
        total_tax = income * TAX_RATE_LOW
    else:
        total_tax = income * TAX_RATE_HIGH

    take_home_pay = income - total_tax
    return total_tax, take_home_pay

def get_valid_number(prompt, low, high):
    number = float(input(prompt))
    while number < low or number > high:
        print("Invalid input")
        number = float(input(prompt))
    return number

main()
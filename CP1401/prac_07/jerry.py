def get_valid_number(prompt):
    while True:
        number = int(input(prompt))
        if number >= 0:
            return number
        else:
            print("Invalid input;enter a number")

def convert_miles_to_kilometers(miles):
    return miles * 1.60934

def determine_fine(amount_over_limit):
    if amount_over_limit <= 0:
        return 0
    elif amount_over_limit < 11:
        return 322
    elif amount_over_limit >= 11 and amount_over_limit < 20:
        return 483
    elif amount_over_limit > 20 and amount_over_limit < 30:
        return 725
    elif amount_over_limit > 30 and amount_over_limit < 40:
        return 1209
    else:
        return 1854

def main():
    speed_in_miles = get_valid_number("Your speed in miles per hour: ")
    speed_limit_km = get_valid_number("Speed limit in km/h: ")

    speed_in_km = convert_miles_to_kilometers(speed_in_miles)
    amount_over_limit = speed_in_km - speed_limit_km
    fine = determine_fine(amount_over_limit)

    print(f"Your speed of {speed_in_km:.1f} km/h ", end="")
    if fine == 0:
        print("has not exceeded the speed limit - no fine :)")
        print("Farewell")
        return

    print(f"was over the limit by {amount_over_limit:.1f} km/h.")
    print(f"Your fine will be $ {fine:.2f}")

    balance = get_valid_number("Enter your current bank balance: ")
    new_balance = balance -fine
    print(f"Your bank balance after fine will be $ {new_balance:.2f}")
    print("Don't speed again, OK?")
    print("Farewell")

main()
"""CP1401 - Practical 10 - Debugging.
You do not need to write pseudocode for this question.
Explain the problems (not the solution, not the style issues):
First of all, random number range used (0,101) which produces 102 values and it is incorrect.
get_valid_amount required the user to pass amount, which caused erros.
play() did not always return a winning value, which caused None to be added to money in main()
Valid choices were defined as a string
Money output was not formatted and displayed long decimals
Variables like choice were unnecessary


Describe your debugging process:
I ran the program and after my two input, it crashed. I checked the random number range and confirmed it was giving outside
1-100, causing troubles. The winning paths did not return a value, that caused None to be added to the balance. Next I found
get_valid_amount() could not re-prompt correctly unless the first one is valid. Finally, I reprogrammed the money output to two
decimal places and tested few runs and all behaved correctly.

Fix the code in-place below
"""
import random

VALID_CHOICES = 'AC'
CONSERVATIVE_CHANCE = 40
CONSERVATIVE_REWARD = 50
AGGRESSIVE_CHANCE = 10
AGGRESSIVE_REWARD = 80


def main():
    money = 100
    print("Welcome to the futility of gambling!")
    print("You start with a balance of $100.")
    while money > 0:
        result = play(money)
        money = money + result
        print(f"Your new balance is ${money:.2f}")
    print("You lost :)")


def get_valid_amount(balance, amount=None):
    """Get a valid amount from the user within balance."""
    while amount is None or amount < 0 or amount > balance:
        if amount is not None:
            print("Invalid amount")
        amount = int(input("Enter amount to play: "))
    return amount


def play(balance):
    """Calculate and display whether win or lose based on chance."""
    amount = int(input("Enter amount to play: "))
    amount_to_risk = get_valid_amount(balance, amount)

    choice = ''
    while choice not in VALID_CHOICES:
        choice = input("(C)onservative, (A)ggressive: ").upper()
        if choice not in VALID_CHOICES:
            print("Invalid choice")

    # Correct random range: 1–100 inclusive
    risk_chance = random.randint(1, 100)

    if choice == "C":
        if risk_chance <= CONSERVATIVE_CHANCE:
            result = amount_to_risk * (CONSERVATIVE_REWARD / 100)
            print(f"Congratulations! You earned ${result:.2f}")
            return result
        else:
            print(f"You lost ${amount_to_risk:.2f}")
            return -amount_to_risk

    else:  # choice == "A"
        if risk_chance <= AGGRESSIVE_CHANCE:
            result = amount_to_risk * (AGGRESSIVE_REWARD / 100)
            print(f"Congratulations! You earned ${result:.2f}")
            return result
        else:
            print(f"You lost ${amount_to_risk:.2f}")
            return -amount_to_risk


main()
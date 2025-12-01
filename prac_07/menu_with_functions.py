import random
from random import choice

DEFAULT_LOW = 1
DEFAULT_HIGH = 10
MAX_HIGH_LIMIT = 100

def main():
    print("Welcome to the advanced guessing game")

    user_name = input("Enter your name:")
    low = DEFAULT_LOW
    high = DEFAULT_HIGH
    number_of_games = 0
    high_score = None

    choice = input("(P)lay, (S)et limits, (Q)uit:").upper()
    while choice != "Q":
        if choice == "P":
            guesses = play(low, high)
            number_of_games += 1
            if high_score is None or guesses < high_score:
                high_score = guesses
                print(f"New high score: {high_score} guesses!")

        elif choice == "S":
            low, high = set_limits(low, high)

        else:
            print("Invalid choice")

        choice = input ("\n(P)lay, (S)et limits, (Q)uit:").upper()

    print(f"\nThanks for playing, {user_name}, with {number_of_games} games!")
    if high_score is not None:
        print(f"Your best game took {high_score} guesses!")

def play(low, high):
    secret = random.randint(low, high)
    number_of_guesses = 1
    guess = int(input(f"Guess a number between {low} and {high}: "))

    while guess != secret:
        number_of_guesses += 1
        if guess < secret:
            print("Higher")
        else:
            print("Lower")
        guess = int(input("Guess a number between {low} and {high}: "))

    print(f"Correct! You got it in {number_of_guesses} guesses!")
    return number_of_guesses

def set_limits(current_low, current_high):
    print("Set new limits:")

    new_low = int(input(f"Enter new low value: "))
    while new_low < 1 or new_low >= current_high:
        print(f"Invalid. Low must be >=1 and less than current high ({current_high}).")
        new_low = int(input(f"Enter new low value: "))

    new_high = int(input(f"Enter new high value: "))
    while new_high <= new_low or new_high > MAX_HIGH_LIMIT:
        print(f"Invalid. High must be greater than low and <= {MAX_HIGH_LIMIT}.")
        new_high = int(input(f"Enter new high value: "))

    print(f"Limits updated: low = {new_low}, high = {new_high}")
    return new_low, new_high


main()
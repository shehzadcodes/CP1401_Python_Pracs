"""
CP1401 2025 TR3 Assignment 1
Program 1 - Lecture Tracker
Name: Shehzad Rashid Chowdhury
Date started: 23/10/2025

Pseudocode:
display title
get number_of_weeks
if number_of_weeks < 0 or number_of_weeks > 10 then
    display "Invalid number of weeks. Using the maximum of 10."
    set number_of_weeks = 10
set total_percentage = 0
for week_number in range (1, number_of_weeks + 1):
    get weekly_percentage
    while weekly_percentage < 0 or weekly_percentage > 100 then
        display "Invalid Percentage."
        get weekly_percentage again
    add weekly_percentage to total_percentage
calculate average = total_percentage / number_of_weeks
display average
if average == 100 then
    display "Great job! You are doing the recommend minimum amount of lecture watching
else
    calculate remaining = 100 - average
    display "You still have {remaining}% of the lectures to catch up on. You can do it!"

"""

MAX_WEEKS = 10

print("Lecture Tracker - How are you going with watching lecture videos?")
number_of_weeks = int(input("Number of weeks so far: "))

if number_of_weeks < 0 or number_of_weeks > MAX_WEEKS:
    print(f"Invalid number of weeks. Using the maximum of {MAX_WEEKS}.")
    number_of_weeks = MAX_WEEKS

total_percentage = 0

for week_number in range(1, number_of_weeks + 1):
    weekly_percentage = float(input(f"Week {week_number} percentage of lecture videos watched: "))
    while weekly_percentage < 0 or weekly_percentage > 100:
        print("Invalid Percentage.")
        weekly_percentage = float(input(f"Week {week_number} percentage of lecture videos watched: "))
    total_percentage += weekly_percentage

average = total_percentage / number_of_weeks

print(f"\nYour average percentage lecture watching was {average:.1f}%.")

if average == 100:
    print("Great job! You are doing the recommend minimum amount of lecture watching")
else:
    reamining_percentage = 100 - average
    print(f"You still have {reamining_percentage}% of the lectures to catch up on. You can do it!")


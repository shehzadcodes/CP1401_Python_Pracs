#1. Error Checking

MIN_LEVEL = 1
MAX_LEVEL = 10
SALARY_RATE = 5000

worker_level = int(input(f"Enter the worker level ({MIN_LEVEL}-{MAX_LEVEL}): "))

while worker_level < MIN_LEVEL or worker_level > MAX_LEVEL:
    print("Invalid worker level")
    worker_level = input(f"Enter the worker level ({MIN_LEVEL}-{MAX_LEVEL}): ")

salary = worker_level * SALARY_RATE

print(f"With work level {worker_level}, your salary is ${salary}")

#2. Number Sequences
#a.

for number in range(1, 101, 2):
    print(number)

#b.

for year in range(1896, 2025, 4):
    print(year, end= ' ')
print()

#c.

for i in range(1,11):
    print(i*5)

#3. Menus

#Pseudocode

#display menu
#get choice
# while choice != 'q':
    #if choice == 's':
        #display ":)"
    #elif choice == 'f':
        #display ":("
    #else
        #display "Invalid Choice"
#display menu
#get choice
#display "Farewell"

print("(S)miley")
print("(F)rowny")
print("(Q)uit")

choice = input(">>> ") .lower()

while choice != 'q':
    if choice == 's':
        print(":)")
    elif choice == 'f':
        print(":(")
    else:
        print("Invalid choice")

print("(S)miley")
print("(F)rowny")
print("(Q)uit")

choice = input(">>> ") .lower()
print("Farewell")

#4. Accumulation

#Average Age

total = 0
count = 0
age = int(input("Enter the age (-1 to stop):"))

while age != -1:
    total = total + age
    count = count + 1
    age = int(input("Enter the age (-1 to stop):"))
if count > 0:
    average = total/count
    print("Average age is", average)
else:
    print("No ages entered")

#Smileys Count

smiley = 0
frowny = 0

choice = input("(S)miley, (F)rowny, (Q)uit: ").lower()
while choice != 'q':
    if choice == 's':
        print(":)")
        smiley = smiley + 1
    elif choice == 'f':
        print(":(")
        frowny = frowny + 1
    else:
        print("Invalid choice")

choice = input("(S)miley, (F)rowny, (Q)uit: ").lower()

print("Farewell")
print("You printed", smiley, "smiley and", frowny, "frownies")

#Total Numbers (Definite Loop)

count = int(input("How many numbers do you want to add up? "))
total = 0

for i in range(count):
    number = float(input("Enter number: "))
    total = total + number

print("The total is", total)

#5. Guessing game

SECRET = 6
guess = int(input("Guess a number: "))
tries = 1

while guess != SECRET:
    if guess < SECRET:
        print("Higher")
    else:
        print("Lower")
    guess = int(input("Guess a number: "))
    tries = tries + 1

print("You got it in", tries, "guesses!")

#6. Nested Loops
#1. Times Table
for i in range(1,16):
    for j in range(1,16):
        print("{:4}".format(i*j), end=" ")
    print()

#2. Random secrets

import random
secret = random.randint(1,10)

guess = int(input("Guess a number between 1 and 10: "))
tries = 1

while guess != secret:
    if guess < secret:
        print("Higher")
    else:
        print("Lower")
    guess = int(input("Guess again: "))
    tries = tries + 1
print("You got it in", tries, "guesses!")

#3. Loopy loops

rows = int(input("Rows: "))
cols = int(input("Cols: "))

for i in range(1,rows+1):
    for j in range(cols):
        print(i, end=" ")
    print()

#4. Seriously Loopy

rows = int(input("Rows: "))
cols = int(input("Cols: "))

for i in range(rows):
    for j in range(cols):
        print(j%(i+1), end=" ")
    print()
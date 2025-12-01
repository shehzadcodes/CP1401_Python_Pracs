#1. Percentage Change

#Pseudocode:
#display original value
#enter original value
#display change
#enter change
#result = original value + (original value * change)
#display Original value, change, result

original_value = float(input("Enter the original value: "))
change = float(input("Enter the change (example 0.1 or -0.1): "))

result = original_value + (original_value * change)
print(f"Original value: {original_value}, change: {change}, result: {result}")

#2. Time of day

#Pseudocode:
#display time
#enter time
#display coming or going
#enter status

#if time < 12 then
    #print time_note = "It is before noon"
#else
    #print time_note = "It is after noon"

#if status == coming then
    #print status_note = "Hi!"
#else
    #print status_note = "Bye!"
#display time_note, "and you are", status "." status_note

time = int(input("Enter the time of day (0-23): "))
status = str(input("Are you coming or going: "))

if time < 12:
    time_note = "It is before noon"
else:
    time_note = "It is after noon"

if status == "coming":
    status_note = "Hi!"
else:
    status_note = "Bye!"
print(f"{time_note} and you are {status}.{status_note}")

#3. Coffee Orders

#Pseudocode:
#display white or black coffee
#enter coffee_type .lower()
#display size: small, medium or large
#enter size .lower()
#decision of prize based on size
#if size == small then
    #price = 3
#elif size == medium then
    #price = 4
#elif size == large then
    #price = 5
#else
    #price = 5 most expensive size
#adding extra cost for white coffee
#if coffee_type == "white" then
    #price = price + 1
#elif coffee_type == "black" then
    #price = price
#else
    #price = price + 1 (most expensive)
#display "Your coffee costs $", price

coffee_type = input("White or Black?: ").lower()
size = input("What size? Small, Medium or Large: ").lower()

if size == "small":
    price = 3
elif size == "medium":
    price = 4
elif size == "large":
    price = 5
else:
    price = 5

if coffee_type == "white":
    price = price + 1
elif coffee_type == "black":
    price = price
else:
    price = price + 1

print("Your coffee costs $", price)

#4. Coffee orders with Error-Checking

#Pseudocode:
#repeat
    #display white or black coffee
    #enter coffee_type .lower()
#until coffee_type is "white" or "black"
#repeat
    #display size: small, medium or large
    #enter size .lower()
#until size is "small" or "medium" or "large"
#if size == small then
    #price = 3
#elif size == medium then
    #price = 4
#else
    #price = 5
#if coffee-type == "white" then
    #price = price + 1
#display "Your", size, coffee_type, "coffee costs $", price

while True:
    coffee_type = input("White or Black?: ").lower()
    if coffee_type == "white" or coffee_type == "black":
        break
    else:
        print("Sorry. Please enter 'White' or 'Black'.")
while True:
    size = input("What size? Small, Medium or Large: ").lower()
    if size == "small" or size == "medium" or size == "large":
        break
    else:
        print("Sorry. Please enter 'small' or 'medium' or 'large'.")

if size == "small":
    price = 3
elif size == "medium":
    price = 4
else:
    price = 5
if coffee_type == "white":
    price = price + 1

print(f"Your {size} {coffee_type} coffee costs ${price}")

#5. Accumulation

#Pseudocode:
#display the low value
#display the high value
#total = 0
#for number from low to high
    #display number
    #total = total + number
#display "totals", total

low = int(input("Enter the low value: "))
high = int(input("Enter the high value: "))
total = 0
for number in range(low, high + 1):
    print(number, end=" ")
    total = total + number
print(f"Totals: {total}")

#Pseudocode:
#repeat
    #display the low value
    #display the high value
    #until high > low
#total = 0
#for number from low to high
    #display number
    #total = total + number
#display "totals:", total

while True:
    low = int(input("Enter the low value: "))
    high = int(input("Enter the high value: "))
    if high > low:
        break
    else:
        print("High value must be greater than low value. Try again.")

total = 0
for number in range(low, high + 1):
    print(number, end=" ")
    total = total + number
print(f"Totals: {total}")

#6. Debugging

age = int(input("Age: "))
if age < 18:
    print("Entry refused")
elif age < 30:
    print("Limited entry allowed")
elif age > 30:
    print("Full entry allowed")

#Test Values:
# 16 - Under 18 - Entry refused
# 19 - Under 30 - Limited entry allowed
# 28 - Under 30 - Limited entry allowed
# 30 - 30 -       Nothing printed
# 35 - Above 30 - Full entry allowed

#correct code:

age = int(input("Age: "))
if age < 18:
    print("Entry refused")
elif age < 30:
    print("Limited entry allowed")
else:
    print("Full entry allowed")

#Test Values:
# 16 - Under 18 - Entry refused
# 19 - Under 30 - Limited entry allowed
# 28 - Under 30 - Limited entry allowed
# 30 - Falls under else statement - Full entry allowed
# 35 - Above 30 - Full entry allowed
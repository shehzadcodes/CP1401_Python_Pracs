#Pseudocode:
#1. Get user income
#2. if income < TAX_FREE_LIMIT -> tax = 0
#3. else if income <= LOWER_RATE_LIMIT -> tax = income * LOWER_RATE
#4. else -> tax = income * HIGHER_RATE
#5. print the tax amount

#1. Tax
TAX_RATE_LOW = 0.05
TAX_RATE_MID = 0.02
TAX_RATE_HIGH = 0.1
TAX_THRESHOLD_LOW = 100
TAX_THRESHOLD_MID = 500
TAX_THRESHOLD_HIGH = 1000

print("Python Party Tax Program - Where Tax is a Party")
income = float(input("Enter the income: "))

if income < TAX_THRESHOLD_LOW:
    tax = 0
elif income < TAX_THRESHOLD_MID:
    total = income * TAX_RATE_MID
elif income <= TAX_THRESHOLD_HIGH:
    tax = income * TAX_RATE_LOW
else:
    total_tax = income * TAX_RATE_HIGH
    take_home_pay = income - total_tax


print("Total Tax: $", total_tax,sep="")
print("Take home pay: $", take_home_pay, sep="")

#2. Car Insurance

age = int(input("Enter your age: "))
if age < 18:
    print("Hire refused")
elif age < 25:
    print("Insurance required")
else:
    print("Insurance not required")
# Test result:
# 1. 16 - Hire refused
# 2. 23 - Insurance required
# 3. 26 - Insurance not required

#3. Simple Password Checker

SECRET_PASSWORD = "shehzad.473"

user_password = input("Enter your password: ")
if user_password == SECRET_PASSWORD:
    print("Access granted")
else:
    print("Access denied")

#4. Basketball

number_of_shots_attempted = int(input("Number of shots attempted: "))
number_of_shots_made = int(input("Number of shots made: "))

shot_percentage = (number_of_shots_made / number_of_shots_attempted) * 100
print(f"Your shooting percentage is {shot_percentage:.2f}%")

if shot_percentage >= 50:
    print("That's great!")

#5. Rock of Ages

age = int(input("Enter your age: "))
if age <0 or age > 120:
    print("Invalid age")
else:
    if age < 5:
        print("You are a little kid")
    elif age < 18:
        print("You are a teenager")
    elif age < 25:
        print ("You are an adult now!")
    elif age < 60:
        print("Adulthood has no mercy, right?")
    else:
        print("Enjoy your final days - You've come a long way!")

#6. Speeding Fines

user_speed = int(input("Enter your speed (km/h): "))
speed_limit = int(input("Enter your speed limit (km/h): "))

over_speed = user_speed - speed_limit
if over_speed < 11:
    print("Your fine is $322")
elif over_speed >= 11 and over_speed < 20:
    print("Your fine is $483")
elif over_speed > 20 and over_speed < 30:
    print("Your fine is $725")
elif over_speed > 30 and over_speed < 40:
    print("Your fine is $1,209")
else:
    print("Your fine is $1,854")
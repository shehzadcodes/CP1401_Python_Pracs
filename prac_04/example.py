MINIMUM_MONTH = 1
MAXIMUM_MONTH = 12
HALF_YEAR = (MAXIMUM_MONTH - MINIMUM_MONTH +1 ) // 2

birth_month = int(input(f"Enter the birth month ({MINIMUM_MONTH}-{MAXIMUM_MONTH}): "))

while birth_month < MINIMUM_MONTH or birth_month > MAXIMUM_MONTH:
    print("Invalid Month")
    birth_month = int(input(f"Enter the birth month({MINIMUM_MONTH}-{MAXIMUM_MONTH}): "))

for i in range(MINIMUM_MONTH, birth_month + 1):
    print(i, end="")
print()

if birth_month <= HALF_YEAR:
    print("That month is in the first half of the year")
else:
    print("That month is in the second half of the year")

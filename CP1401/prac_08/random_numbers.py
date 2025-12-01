import random

count = int(input("How many random numbers: "))
max_number = int(input("Maximum number: "))

numbers = []
for i in range(count):
    num = random.randint(0, max_number)
    numbers.append(num)

print(f"The numbers are: {numbers}")
print(f"The minimum is {min(numbers)}")
print(f"The maximum is {max(numbers)}")

random_choice = numbers[random.randint(0, len(numbers)-1)]
print(f"A randomly chosen number is {random_choice}")

reversed_list = list(numbers)
reversed_list.reverse()
print(f"The numbers reversed are {reversed_list}")

sorted_list = sorted(numbers)
print(f"The numbers sorted are {sorted_list}")

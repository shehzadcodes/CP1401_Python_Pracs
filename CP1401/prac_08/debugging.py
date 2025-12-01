# Debug program 1 - friends' names
names = ["Abby", "Jerome", "Olivia", "Monique"]
print("My friends' names: ")
for i in range(1, len(names)):
    print(f"{i}. {names[i]}")
last_number = len(names)
print(f"The last name (number {last_number}) is {names[last_number]}")

# Problem(s) for program 1:
# here range(1, len(names)) starts at 1 instead of 0, so we can't get Abby printed.
# here last_number = len(names), which is index error (because list indices go from 0 to len-1. Therefore, correct index = len(names) - 1
# when printing, we have {names{[i]}, but if i = 1, we get Jerome, but this mismatches the actual index.
# Fixed code for program 1:
names = ["Abby", "Jerome", "Olivia", "Monique"]
print("My friends' names: ")
for i in range(1, len(names)):
    print(f"{i+1}. {names[i]}")

last_number = len(names)
print(f"The last name (number {last_number}) is {names[last_number - 1]}")

# Debug program 2 - title-casing country names
countries = ("australia", "new zeaLAND", "India")
for i in range(len(countries)):
    countries[i] = countries[i].title()
print(countries)  # country names should be in title-case now

# Problem(s) for program 2:
# we cannot modify countries[i] because tuples cannot be assigned to them
# Fixed code for program 2:
countries = ("australia", "new zeaLAND", "India")
countries = tuple(country.title() for country in countries)
print(countries)
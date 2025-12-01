record = ["Jimmy", "Smith", (8, 12, 1928), "piano"]

first_name = record[0]
last_name = record[1]
birth_tuple = record[2]
instrument = record[3]

print(f"Last name: {last_name}")
print(f"Born: {birth_tuple}")
print(f"{first_name} was born in {birth_tuple[2]} and was a great {instrument} player.")
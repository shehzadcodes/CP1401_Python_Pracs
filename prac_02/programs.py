#1
original_price = float(input("Enter the original price: $"))
discount = original_price * 0.2
new_price = original_price - discount
print("The new price is $", new_price, sep="")

#2
"""
1 mile = 1.60934 kilometres
1 kilometre = 0.621371 miles
enter_distance(km)
distance_travelled(miles) = enter_distance * 0.621371
print("The distance travelled in miles is ", distance_travelled(miles))
"""
distance_travelled = float(input("Enter the distance travelled in kilometers: "))
distance_travelled_in_miles = distance_travelled * 0.621371
print("The distance travelled in miles is ", distance_travelled_in_miles)

#3
"""
daily food cost =
daily activities cost =
number of days =
print("The Trip will cost: ", (daily cost * number of days)+(daily activities cost *number of days)(number of days * 75))
"""
daily_food_cost = float(input("The Daily food cost: "))
daily_activities_cost = float(input("The Daily activities cost: "))
number_of_days = int(input("The number of days: "))
print("The trip will cost: ", (daily_activities_cost * number_of_days)+(daily_food_cost * number_of_days)+ (75 * number_of_days))

#4
#Version 1
total_sleep_in_seconds = int(input("The Total Sleep in seconds: "))
deep_sleep_in_seconds = int(input("Deep Sleep in seconds: "))
percentage = float(deep_sleep_in_seconds / total_sleep_in_seconds)
print("Percentage", percentage)

#Version 2
total_sleep_in_seconds = int(input("The Total Sleep in seconds: "))
deep_sleep_in_seconds = int(input("Deep Sleep in seconds: "))
percentage = float(deep_sleep_in_seconds / total_sleep_in_seconds)

deep_minutes = deep_sleep_in_seconds // 60
deep_seconds = deep_sleep_in_seconds % 60

total_sleep_minutes = total_sleep_in_seconds // 60
total_sleep_seconds = total_sleep_in_seconds % 60

print(f"Deep sleep = {deep_minutes}m {deep_seconds}s")
print(f"Total sleep = {total_sleep_minutes}m {total_sleep_seconds}s")
print(f"Percentage =   {percentage * 100}%")

original_price = float(input("Enter the original price: $"))
surchange_rate = float(input("Surchange % (e.g. 0.15 is 15%): $"))
extra_charge = original_price * surchange_rate
total_price = original_price + extra_charge
print("The total meal price is $", total_price, sep="")
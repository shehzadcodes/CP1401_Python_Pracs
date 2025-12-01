#Pseudocode:
#repeat
    #display menu
        #(I)nstructions
        #(C)alculate
        #(Q)uit
    #input choice .lower()
    #if choice == "i" then
        #display messages:
            #"Enter the number of products you want to buy and your chosen price."
            #"If you buy 0-5 items, they're full price, over 5 times each one is 10% off!"
    #else if choice == "c" then
        #repeat
            #display "Number of products: "
            #input number_of_products
            #if number_of_products < 0 then
                #display "Invalid input"
        #until number_of_products >= 0
        #repeat
            #display "Price: "
            #input price
            #if price <= 0 then
                #display "Invalid input"
        #until price > 0
        #if number_of_products > 5 then
            #total = number_of_products * (price * 0.9)
        #else
            #total = number_of_products * price

        #display number_of_products, " x $", price,
                #"products = $", total
        #elif == "q" then
            #display "Farewell"
        #else
            #display "Invalid choice"
#until choice == "q"

MENU =  """
(I)nstructions
(C)alculate
(Q)uit       
"""

def instructions():
    print("Enter the number of products you want to buy and your chosen price.")
    print("If you buy 0-5 items, they're full price, over 5 items and each is 10% off!")

def cost_calculation():
    while True:
        number_of_products = int(input("Number of products: "))
        if number_of_products >= 0:
            break
        print("Invalid input.")

    while True:
        price =  float(input("Price: "))
        if price > 0:
            break
        print("Invalid input.")

    if number_of_products > 5:
        total = number_of_products * (price * 0.9)
    else:
        total = number_of_products * price

    print(f"{number_of_products} x ${price:.2f} products = ${total:.2f}")
def main():
    choice = ""
    while choice != "q":
            print(MENU, end=" ")
            choice = input("Choice: ").lower()

            if choice == "i":
                instructions()
            elif choice == "c":
                cost_calculation()
            elif choice == "q":
                print("Farewell")
            else:
                print("Invalid input.")
main()
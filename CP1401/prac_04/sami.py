# ------------------------------------------------------------
# Simple Banking Application
# ICT100 - Programming in Python
# ------------------------------------------------------------
# User Stories Implemented:
# 1. Application Name
# 2. Exit Option
# 3. Menu System
# 4. Create Savings Account
# 5. Print Account Details
# 6. Create Credit Account
# 7. Deposit Money
# 8. Withdraw Money
# ------------------------------------------------------------

# Global variables for account details
account_name = ""
account_type = ""
balance = 0.0
interest_rate = 0.02           # 2% interest for savings
monthly_fee = 5.0              # $5 fee for savings
credit_limit = -500.0          # Max overdraft for credit account
credit_charge = 20.0           # Monthly charge if credit overdrawn


# ------------------------------------------------------------
# 1. Application Name
# ------------------------------------------------------------
def show_app_name():
    print("\n===============================")
    print("     SIMPLE BANK APPLICATION    ")
    print("===============================")
    print("Welcome to your simple bank!\n")


# ------------------------------------------------------------
# 2. Exit the program
# ------------------------------------------------------------
def exit_program():
    print("\nThank you for using Simple Bank Application.")
    print("Goodbye!\n")
    exit()


# ------------------------------------------------------------
# 3. Menu System
# ------------------------------------------------------------
def show_menu():
    print("\nPlease choose an option:")
    print("1. Create Savings Account")
    print("2. Create Credit Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Print Account Details")
    print("6. Exit")


# ------------------------------------------------------------
# 4. Create Savings Account
# ------------------------------------------------------------
def create_savings_account():
    global account_name, account_type, balance
    if account_type != "":
        print("\nAn account already exists. You can only have one account.")
        return

    account_name = input("Enter your account name: ")
    balance = float(input("Enter your opening balance: "))

    if balance < 0:
        print("Balance must be greater than zero for a Savings Account.")
        balance = 0.0
        return

    account_type = "Savings"
    print(f"\nSavings Account created successfully for {account_name}!")
    print(f"Starting balance: ${balance:.2f}")


# ------------------------------------------------------------
# 6. Create Credit Account
# ------------------------------------------------------------
def create_credit_account():
    global account_name, account_type, balance
    if account_type != "":
        print("\nAn account already exists. You can only have one account.")
        return

    account_name = input("Enter your account name: ")
    balance = 0.0
    account_type = "Credit"
    print(f"\nCredit Account created successfully for {account_name}!")
    print(f"Credit limit: ${credit_limit:.2f}")


# ------------------------------------------------------------
# 7. Deposit Money
# ------------------------------------------------------------
def deposit_money():
    global balance, account_type
    if account_type == "":
        print("\nYou must create an account first.")
        return

    amount = float(input("Enter deposit amount: "))
    if amount <= 0:
        print("Deposit amount must be positive.")
        return

    balance += amount
    print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")


# ------------------------------------------------------------
# 8. Withdraw Money
# ------------------------------------------------------------
def withdraw_money():
    global balance, account_type
    if account_type == "":
        print("\nYou must create an account first.")
        return

    amount = float(input("Enter withdrawal amount: "))
    if amount <= 0:
        print("Withdrawal amount must be positive.")
        return

    # For Savings Account
    if account_type == "Savings":
        if amount > balance:
            print("Insufficient funds! You cannot overdraw a savings account.")
            return
        balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${balance:.2f}")

    # For Credit Account
    elif account_type == "Credit":
        if balance - amount < credit_limit:
            print("Withdrawal denied! Credit limit exceeded.")
            return
        balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${balance:.2f}")


# ------------------------------------------------------------
# 5. Print Account Details
# ------------------------------------------------------------
def print_account_details():
    global account_name, account_type, balance
    if account_type == "":
        print("\nNo account has been created yet.")
        return

    print("\n------ ACCOUNT DETAILS ------")
    print(f"Account Name : {account_name}")
    print(f"Account Type : {account_type}")
    print(f"Balance      : ${balance:.2f}")

    if account_type == "Savings":
        print(f"Interest Rate: {interest_rate * 100:.1f}%")
        print(f"Monthly Fee  : ${monthly_fee:.2f}")
    else:
        print(f"Credit Limit : ${credit_limit:.2f}")
        print(f"Overdue Fee  : ${credit_charge:.2f}")
    print("-----------------------------")


# ------------------------------------------------------------
# Main Program Loop
# ------------------------------------------------------------
def main():
    show_app_name()
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            create_savings_account()
        elif choice == "2":
            create_credit_account()
        elif choice == "3":
            deposit_money()
        elif choice == "4":
            withdraw_money()
        elif choice == "5":
            print_account_details()
        elif choice == "6":
            exit_program()
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# ------------------------------------------------------------
# Run the program
# ------------------------------------------------------------
main()

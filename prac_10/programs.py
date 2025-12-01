# Pseudocode:
#
#1. print_line(length)
# funtion print_line(length)
#   print "-" repeated lenght times
# end function
#
# question_1():
# function question_1
#   call print_line(5)
#   call print_line(10)
#   call print_line(20)
# end function
#
#2. is_even(number)
# function is_even(number)
#   if number mod 2 == 0 then
#       return true
#   else
#       return false
#   end if
# end function
#
# question_2():
# function question_2
#   get number from user
#   if is_even(number) then
#       print number is even
#   else
#       print number is odd
#   end if
# end function
#
#3. function get_non_empty_string(prompt)
#       get input from user using prompt
#       while input is ""
#           print error
#           get input again
#       end while
#       return input
#   end function
#
# function question_3
#   name = get_non_empty_string("Name: ")
#   birthplace = get_non_empty_string("Birthplace: ")
#   print "Hi name from birthplace!"
# end function
#
#4. question_4(): Number list
# function question_4()
#   get minimum from user
#   get maximum from user
#   while maximum <= minimum
#       print error
#       get maximum again
#   end while
#   create list of all integers from minimum to maximum inclusive
#   display list
# end function

def print_line(length):
    print("-" * length)

def question_1():
    print_line(5)
    print_line(10)
    print_line(20)

def is_even(number):
    return number % 2 == 0

def question_2():
    some_number = int(input("Number: "))
    if is_even(some_number):
        print(f"{some_number} is even")
    else:
        print(f"{some_number} is odd")

def get_non_empty_string(prompt):
    result = input(prompt)
    while result == "":
        print("Input cannot be blank")
        result = input(prompt)
    return result

def question_3():
    name = get_non_empty_string("Name: ")
    birthplace = get_non_empty_string("Birthplace: ")
    print(f"Hi {name} from {birthplace}!")

def question_4():
    minimum = int(input("Minimum number: "))
    maximum = int(input("Maximum number: "))

    while maximum <= minimum:
        print(f"Your maximum must the greater than {minimum}.")
        maximum = int(input("Maximum number: "))

    numbers = list(range(minimum, maximum+1))
    print(numbers)

def main():
    print("Which question do you want to run? (1-4)")
    choice = input("> ")

    if choice == "1":
        question_1()
    elif choice == "2":
        question_2()
    elif choice == "3":
        question_3()
    elif choice == "4":
        question_4()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
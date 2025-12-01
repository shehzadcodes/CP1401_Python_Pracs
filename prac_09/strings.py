# Question 1: Extract values from data strings
# Pseudocode:
# For each string in the list:
#     find index "="
#     find index "%"
#     strip spaces
#     convert to float
#     display value

def question_1():
    data_strings = ["Result = 95%", "Final Score = 8%", "Relative Value = 178%",
                    "Something else that's very important = 9.2%", "x = 42%"]

    for text in data_strings:
        start = text.find("=") + 1
        end = text.find("%")
        value_as_string = text[start:end].strip()
        value = float(value_as_string)
        print(value)

# Question 2: Extract year from DOB and calculate age
# Pseudocode:
#   ask user dob
#   find the year using slicing after the last "/"
#   convert year into int
#   compute age next year using CURRENT_YEAR constant
#   display message

CURRENT_YEAR = 2025
def question_2():
    dob = input("DOB: ")
    year = int(dob[-4:])
    print(f"You were born in {year}.")
    print(f"You will turn {CURRENT_YEAR - year + 1} in {CURRENT_YEAR + 1}.")

# Question 3: Subject Code Processing
# Pseudocode:
# Loop until user enters blank
#   read subject code
#   extract first 2 chars
#   extract 3rd char
#   determine IT or not
#   display formatted result

def question_3():
    while True:
        code = input("Enter subject code: ")
        if code == "":
            break

        discipline = code[:2]
        year_digit = code [2]

        it_string = "IT" if discipline == "CP" else ""
        if year_digit == "1":
            year_string = "first-year"
        elif year_digit == "2":
            year_string = "second-year"
        elif year_digit == "3":
            year_string = "third-year"
        else:
            year_string = "Masters or other"

        print(f"That is a {year_string}{it_string} subject.")
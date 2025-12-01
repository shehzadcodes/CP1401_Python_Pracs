def calculate_bmi(height, weight):
    return weight / (height ** 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    elif bmi < 30:
        return "overweight"
    else:
        return "obese"

def save_bmis(number_of_people, filename):
    out_file = open(filename, "w")

    for i in range(1, number_of_people + 1):
        print(f"Person {i}")
        height = float(input("Enter height (m): "))
        weight = float(input("Enter weight (kg): "))
        bmi = calculate_bmi(height, weight)
        out_file.write(f"{bmi}\n")

    out_file.close()

def display_bmi_categories(filename):
    in_file = open(filename, "r")

    print("\nBMI Categories")
    for line in in_file:
        bmi = float(line)
        category = get_bmi_category(bmi)
        print(f"BMI {bmi:.1f}, considered {category}")

    in_file.close()

def main():
    filename = input("Filename: ")
    number_of_people = int(input("Enter the number of people: "))
    save_bmis(number_of_people, filename)
    print()
    display_bmi_categories(filename)

if __name__ == "__main__":
    main()
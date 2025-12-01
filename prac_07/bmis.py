def calculate_bmi(height, weight):
    return weight / (height ** 2)

def determine_weight_category(bmi):
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"

def main():
    for height_cm in range (150, 191, 10):
        height = height_cm / 100

        for weight in range (50, 101, 10):
            bmi = calculate_bmi(height, weight)
            category = determine_weight_category(bmi)
            print(f"Height {height:.1f}m, Weight {weight:4}kg ="
                  f"BMI {bmi:.1f}, Considered {category}")

main()
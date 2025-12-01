import random

def determine_jcu_grade(score):
    if score < 50:
        return "F"
    elif score < 65:
        return "P"
    elif score < 75:
        return "C"
    elif score < 85:
        return "D"
    else:
        return "HD"

def test_determine_jcu_grade():
    test_scores = [
        (40, "F"),
        (49.5, "F"),
        (50.5, "P"),
        (63.5, "P"),
        (66, "C"),
        (74.9, "C"),
        (77, "D"),
        (84, "D"),
        (88, "HD"),
        (99, "HD"),
    ]
    for score, expected in test_scores:
        actual = determine_jcu_grade(score)
        print(f"Score: {score}: expected: {expected}, got {actual}")

def main():
    score = float(input("Score: "))
    while score >= 0:
        grade = determine_jcu_grade(score)
        print(f"The score is {score} and grade is {grade}")
        score = float(input("Score: "))

    count = int(input("How many random scores: "))
    for _ in range(count):
        random_score = random.randint(0, 100)
        grade = determine_jcu_grade(random_score)
        print(f"{random_score} = {grade}")

test_determine_jcu_grade()

main()
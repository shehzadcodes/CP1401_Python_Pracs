#Pseudocode:
"""
NUMBERS_OF_SCORES = 4

function get_grade(score):

    if score < 50:
        return "N"
    elif score < 65:
        return "P"
    elif score < 75:
        return "C"
    elif score < 85:
        return "D"
    else:
        return "HD"


function main():
    scores = []

    for i in range(NUMBERS_OF_SCORES):
    get score
    while score < 0 or score > 100:
        display error
        get score again
    add score to scores list

    for each score in scores:
        grade = get_grade(score)
        display score and grade

    average = sum of scores / NUMBERS_OF_SCORES
    display average

    if last score > average:
        trend = "positive"
    else:
        trend = "negative"
    display trend
"""

NUMBERS_OF_SCORES = 4

def get_grade(score):
    if score < 50:
        return "N"
    elif score < 65:
        return "P"
    elif score < 75:
        return "C"
    elif score < 85:
        return "D"
    else:
        return "HD"

def main():
    scores = []

    for i in range(NUMBERS_OF_SCORES):
        score = float(input(f"Score {i+1}:"))

        while score < 0 or score > 100:
            print("Invalid score - must be between 0 and 100.")
            score = float(input(f"Score {i+1}: "))

        scores.append(score)

    for i in range(NUMBERS_OF_SCORES):
        grade = get_grade(scores[i])
        print(f"Score {i+1} was {scores[i]:6.1f}, which is {grade}")

    average = sum(scores) / NUMBERS_OF_SCORES
    print(f"The average score was {average}")

    if scores[-1] > average:
        print("The trend is positive")
    else:
        print("The trend is not positive")


main()
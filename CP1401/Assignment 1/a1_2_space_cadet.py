"""
CP1401 2025 TR3 Assignment 1
Program 2 - Space Cadet Results
Name: Shehzad Rashid Chowdhury
Date started: 23/10/2025

Pseudocode:
display welcome
get practical_score
get exam_score
calculate total_score = practical_score + exam_score
display total_score

if total_score < 50 then
    display "You failed. Please try again next year."
else
    if practical_score >= exam_score then
        display "You will become a field agent."
    else
        display "You will become a desk officer."
    if total_score >= 85 then
        display "Congratulations on making the honor roll!"

Explanation: Here, we have used nested if-else and an additional if for the last honor roll condition as the
honor roll can be applied additional to the others that is also a new achievement.

"""

print("Welcome Trainee Space Cadet. How did you do?")
practical_score = int(input("Practical score (0 - 50): "))
exam_score = int(input("Exam score (0 - 50): "))

total_score = practical_score + exam_score
print(f"Your total score is {total_score} out of 100.")

if total_score < 50:
    print("You failed. Please try again next year.")
else:
    if practical_score >= exam_score:
        print("You will become a field agent.")
    else:
        print("You will become a desk officer.")
    if total_score >= 85:
        print("Congratulations on making the honor roll!")
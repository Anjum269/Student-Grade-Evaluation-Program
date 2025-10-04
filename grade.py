# Student Grade Evaluation Program

def calculate_grade(marks):
    if marks >= 85:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 55:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "Fail"

# Accept marks from user
marks = int(input("Enter marks: "))

# Print grade
print("Grade:", calculate_grade(marks))
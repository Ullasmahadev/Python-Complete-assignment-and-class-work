import random
from datetime import date
from collections import Counter
from functools import reduce

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chandrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

# Calculate average for each student
averages = {}

for name, marks in students.items():
    total = reduce(lambda x, y: x + y, marks)
    average = total / len(marks)
    averages[name] = average

# Display averages
print("===== STUDENT PERFORMANCE ANALYZER =====")

for name, average in averages.items():
    print(f"{name}: {average:.2f}")

# Find highest average
highest_student = max(averages, key=averages.get)
highest_average = averages[highest_student]

print("\nHighest Average:")
print(f"{highest_student}: {highest_average:.2f}")

# Randomly select one student
selected_student = random.choice(list(students.keys()))

print("\nRandomly Selected Student:")
print(selected_student)

# Display current date
print("\nCurrent Date:")
print(date.today())

# Classify grades using Counter
grades = []

for average in averages.values():
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    grades.append(grade)

grade_count = Counter(grades)

print("\nGrade Classification:")
print(grade_count)
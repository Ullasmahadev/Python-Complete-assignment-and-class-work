import sys
import random
import math
from datetime import date
from collections import defaultdict
from itertools import combinations
from functools import reduce


# Student information
students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 88),

    ("Arjun", "AI", 81),
    ("Megha", "AI", 90),
    ("Ravi", "AI", 76),

    ("Sneha", "Data Science", 89),
    ("Vikas", "Data Science", 84),
    ("Pooja", "Data Science", 91),

    ("Nikhil", "Cyber Security", 79),
    ("Divya", "Cyber Security", 87)
]


# ----------------------------------------
# 1. Get team size from command line
# ----------------------------------------

if len(sys.argv) != 2:
    print("Usage: python allocation.py <team_size>")
    sys.exit()

team_size = int(sys.argv[1])

if team_size <= 0:
    print("Team size must be greater than 0.")
    sys.exit()


# ----------------------------------------
# 2. Group students by department
# ----------------------------------------

departments = defaultdict(list)

for name, department, marks in students:
    departments[department].append((name, marks))


# ----------------------------------------
# Display Project Team Allocation
# ----------------------------------------

print("\n===== PROJECT TEAM ALLOCATION =====")
print(f"Team Size: {team_size}")
print(f"Allocation Date: {date.today()}")


# ----------------------------------------
# 3. Generate and select teams
# ----------------------------------------

for department, student_list in departments.items():

    print(f"\nDepartment: {department}")

    if len(student_list) < team_size:
        print("Not enough students to create a team.")
        continue

    # Generate possible combinations
    possible_teams = list(combinations(student_list, team_size))

    print(f"Possible Teams: {len(possible_teams)}")

    # Randomly select one team
    selected_team = random.sample(possible_teams, 1)[0]

    print("\nSelected Team:")

    marks_list = []

    for i, (name, marks) in enumerate(selected_team, start=1):
        print(f"{i}. {name} - {marks}")
        marks_list.append(marks)

    # ----------------------------------------
    # 4. Calculate total marks using reduce
    # ----------------------------------------

    total_marks = reduce(lambda x, y: x + y, marks_list)

    # ----------------------------------------
    # 5. Calculate average
    # ----------------------------------------

    average_marks = total_marks / len(selected_team)

    # math module
    rounded_average = math.floor(average_marks * 100) / 100

    print(f"Total Marks: {total_marks}")
    print(f"Average Marks: {rounded_average:.2f}")
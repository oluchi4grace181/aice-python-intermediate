# csv_practice.py

import csv

filename = "students.csv"

students = [
    {"name": "John", "age": 20, "course": "Python"},
    {"name": "Mary", "age": 22, "course": "Java"},
    {"name": "David", "age": 21, "course": "HTML"},
    {"name": "Grace", "age": 23, "course": "Data Science"},
]

fieldnames = ["name", "age", "course"]

# Write records to the CSV file
with open(filename, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

# Read records from the CSV file
with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)
    print("Student Information:")
    for row in reader:
        print(
            f"Name: {row['name']}, "
            f"Age: {row['age']}, "
            f"Course: {row['course']}"
        )

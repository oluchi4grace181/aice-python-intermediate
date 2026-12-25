# append_safe.py

import os

filename = "student_records.txt"

# Write the initial records
with open(filename, "w") as file:
    file.write("John - Python Beginner\n")
    file.write("Mary - Python Intermediate\n")
    file.write("David - Python Advanced\n")

# Append two more records without overwriting
with open(filename, "a") as file:
    file.write("Grace - Learning File Handling\n")
    file.write("Peter - Learning CSV Files\n")

# Check that the file exists before reading
if os.path.exists(filename):
    with open(filename, "r") as file:
        print("Student Records:")
        for line in file:
            print(line.strip())
else:
    print("The file does not exist.")

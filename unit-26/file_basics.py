# file_basics.py

filename = "my_notes.txt"

# Write five lines to the file
with open(filename, "w") as file:
    file.write("Welcome to Python file handling.\n")
    file.write("I am learning how to work with files.\n")
    file.write("Python makes file handling easy.\n")
    file.write("Files can store information permanently.\n")
    file.write("Practice helps me improve my skills.\n")

# Read all lines from the file
with open(filename, "r") as file:
    lines = file.readlines()

# Print each line with a number
print("My File Contents:")
for number, line in enumerate(lines, start=1):
    print(f"{number}. {line.strip()}")

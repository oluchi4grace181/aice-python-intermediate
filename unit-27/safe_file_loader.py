def load_student_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Sorry, the file '{filename}' could not be found.")
    else:
        print(f"Successfully loaded '{filename}'.")
        print("Student data:")
        print(content)


if __name__ == "__main__":
    # Create a sample file so the successful case can be tested.
    with open("student_data.txt", "w", encoding="utf-8") as file:
        file.write("Name: Ada\n")
        file.write("Score: 92\n")
        file.write("Course: Python\n")

    # Test with an existing file.
    load_student_data("student_data.txt")

    # Test with a file that does not exist.
    load_student_data("missing_student_data.txt")

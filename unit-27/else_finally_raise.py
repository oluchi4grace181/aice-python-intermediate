def convert_number():
    try:
        number = int(input("Enter a whole number: "))
    except ValueError:
        print("Error: Please enter a valid whole number.")
    else:
        print("Conversion successful!")
        print("Your number is:", number)
    finally:
        print("The number conversion process is complete.")


def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return f"Valid age: {age}"


if __name__ == "__main__":
    convert_number()

    try:
        print(check_age(20))   # Valid case
        print(check_age(-5))  # Invalid case raises ValueError
    except ValueError as error:
        print("Age error:", error)

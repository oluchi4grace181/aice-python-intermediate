def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age (1-120): "))

            if 1 <= age <= 120:
                print("Thank you. Your age is:", age)
                return age

            print("Invalid age. Enter a value from 1 to 120.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    get_valid_age()

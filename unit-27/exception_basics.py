def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."


def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return "Error: Please enter a valid integer."


def safe_list_access(items, index):
    try:
        return items[index]
    except IndexError:
        return "Error: List index is out of range."


if __name__ == "__main__":
    print("Safe divide:")
    print(safe_divide(10, 2))  # Working case
    print(safe_divide(10, 0))  # Failing case

    print("\nSafe convert:")
    print(safe_convert("25"))       # Working case
    print(safe_convert("hello"))    # Failing case

    print("\nSafe list access:")
    numbers = [10, 20, 30]
    print(safe_list_access(numbers, 1))  # Working case
    print(safe_list_access(numbers, 5))  # Failing case

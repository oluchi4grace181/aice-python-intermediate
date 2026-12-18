# safe_division.py

def safe_divide(a, b):
    # Guard clause checks for division by zero
    if b == 0:
        return None, "Error: Division by zero is not allowed."

    result = a / b
    return result, None



# Valid division
result, error = safe_divide(20, 4)

if error:
    print("Valid case:", error)
else:
    print("Valid case: Result =", result)


    # Invalid division
    result, error = safe_divide(10, 0)

    if error:
        print("Invalid case:", error)
    else:
        print("Invalid case: Result =", result)

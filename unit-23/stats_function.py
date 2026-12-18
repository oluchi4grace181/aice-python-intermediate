# stats_function.py

def analyse(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    return minimum, maximum, average



# Calling the function and unpacking returned values
numbers = [10, 20, 30, 40, 50]

minimum, maximum, average = analyse(numbers)

# Printing the results
print("Numbers:", numbers)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Average:", average)

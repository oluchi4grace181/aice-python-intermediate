# Student scores
scores = [85, 45, 72, 30, 90, 55, 68, 40]

# Label each score using a conditional expression
results = ["Pass" if score >= 50 else "Fail" for score in scores]

# Nested list of numbers
nested_numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Flatten the nested list with a nested comprehension
flattened_numbers = [item for sublist in nested_numbers for item in sublist]

print("Scores:", scores)
print("Pass or fail:", results)
print("Nested list:", nested_numbers)
print("Flattened list:", flattened_numbers)

# Two parallel lists
names = ["John", "Mary", "Peter", "Sarah", "David"]
scores = [85, 90, 75, 88, 92]

# Build a dictionary by matching names with scores
student_scores = {name: score for name, score in zip(names, scores)}

# A list with duplicate first letters
first_letters = ["J", "M", "P", "S", "D", "J", "M", "P", "S"]

# Extract unique letters with a set comprehension
unique_letters = {letter for letter in first_letters}

print("Student scores:", student_scores)
print("Original first letters:", first_letters)
print("Unique first letters:", unique_letters)

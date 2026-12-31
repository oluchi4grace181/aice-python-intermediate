# Raw names with inconsistent capitalisation and whitespace
raw_names = [
    "  JOHN DOE ",
    "mary jane",
    " PETER SMITH",
    "sARAH Johnson ",
    "  david brown "
]

# Clean whitespace and standardise capitalisation
cleaned_names = [name.strip().title() for name in raw_names]

# Convert kilometres to miles
kilometres = [5, 10, 15, 20, 25]
miles = [distance * 0.621371 for distance in kilometres]

print("Raw names:", raw_names)
print("Cleaned names:", cleaned_names)
print("Kilometres:", kilometres)
print("Miles:", miles)

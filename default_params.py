def greet_user(name, message="Welcome to python!"):
    print(f"Hello {name}, {message}")


# calling without overriding the default
greet_user("Oluchi")

# calling while overriding the default
greet_user("Michael", "keep learning and growing!")

Local_name = "Oluchi"
counter = 1

print("Local variable:", Local_name)

# Reading a global variable inside a function
print("Global counter:", counter)


def increase_counter():
    # Using global keyword to modify the global variable
    global counter
    counter += 1
    print("Updated counter:", counter)

# calling the functions


increase_counter()
increase_counter()
increase_counter()


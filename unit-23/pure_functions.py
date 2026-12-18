# pure_functions.py

# Global variable for tracking total discounts
running_total = 0



# pure function
def pure_discount(price, discount):
    final_price = price - (price * discount / 100)
    return final_price



# Impure function
def impure_discount(price, discount):
    global running_total

    final_price = price - (price * discount / 100)

    # Modifies the global variable (side effect)
    running_total += final_price

    return final_price



# Calling the pure function several times
print("PURE FUNCTION RESULTS")

print("Price 1:", pure_discount(1000, 10))
print("Price 2:", pure_discount(2000, 20))
print("Price 3:", pure_discount(3000, 15))



# Calling the impure function several times
print("\nIMPURE FUNCTION RESULTS")

print("Price 1:", impure_discount(1000, 10))
print("Price 2:", impure_discount(2000, 20))
print("Price 3:", impure_discount(3000, 15))


print("Running total:", running_total)

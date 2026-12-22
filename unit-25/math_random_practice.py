import math
import random

print("MATH MODULE PRACTICE")
number = 25
print("Square root of 25:", math.sqrt(number))
print("Ceiling of 4.3:", math.ceil(4.3))
print("Value of pi:", math.pi)

print("\nRANDOM MODULE PRACTICE")
print("Random integer:", random.randint(1, 100))

fruits = ["Apple", "Mango", "Orange", "Banana"]
print("Random fruit:", random.choice(fruits))

random.shuffle(fruits)
print("Shuffled fruit list:", fruits)

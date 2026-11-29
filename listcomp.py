numbers = [1, 2, 3, 4, 5]

# List comprehension
squares = [x*x for x in numbers]
print("Squares:", squares)

# Dictionary comprehension
square_dict = {x: x*x for x in numbers}
print("Dictionary:", square_dict)
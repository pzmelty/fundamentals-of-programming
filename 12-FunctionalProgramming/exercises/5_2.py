from functools import reduce

# list of numbers
numbers = [2, 4, 6, 3, 7, 5]

# filters even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# calculates the sum of even numbers
result = reduce(lambda x, y: x + y, even_numbers)

# prints the result
print("Even numbers:", even_numbers)
print("Sum of even numbers:", result)
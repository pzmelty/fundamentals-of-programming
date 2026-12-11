from functools import reduce

# list of numbers
numbers = [1, 2, 3, 4, 5]

# using reduce to sum the numbers
result = reduce(lambda x, y: x + y, numbers)

print(result)
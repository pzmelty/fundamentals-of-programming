# products in stock
stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# calculates total value
total_value = sum(map(lambda x: x[0] * x[1], stock))

# prints the result
print("Products in stock:", stock)
print("Total value:", total_value)
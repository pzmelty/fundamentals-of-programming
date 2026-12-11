# define an anonymous function
is_even = lambda number: number % 2 == 0


# takes a number from keyboard
number = int(input("Enter a number: "))


# checks and prints the result
result = is_even(number)
print(f"Is the number even? {result}")
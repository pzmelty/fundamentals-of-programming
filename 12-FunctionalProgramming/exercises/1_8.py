# define an anonymous function
initials = lambda name, surname: name[0] + surname[0]


# takes name and surname from keyboard
name = input("Enter your name: ")
surname = input("Enter your surname: ")


# calculates and prints initials
result = initials(name, surname)
print(f"Your initials are: {result}")
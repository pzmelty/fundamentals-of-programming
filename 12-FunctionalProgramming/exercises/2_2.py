# list of names
names = [
    'James',
    'Emily',
    'William',
    'Olivia',
    'Benjamin',
    'Sophia',
    'Henry'
]

# prints unsorted list
print("Unsorted list:")
for name in names:
    print(name)

# sorts names by length
sorted_names = sorted(names, key=lambda name: len(name))

# prints sorted list
print("\nSorted list:")
for name in sorted_names:
    print(name)
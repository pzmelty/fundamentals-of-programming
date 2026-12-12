employees = [
    ("Smith", "Lucy"),
    ("Jones", "Janet"),
    ("Lee", "Jerry"),
    ("Jackson", "Peter"),
    ("Johnson", "Rick"),
    ("Lewis", "Terry"),
    ("Clarke", "Robin")
]

result = list(map(lambda x: (x[0].upper(), x[1]), employees))

for last_name, first_name in result:
    print(last_name + ", " + first_name)
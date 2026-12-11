# list of grades
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# filters out grades equal to 2.0
positive_grades = list(filter(lambda x: x != 2.0, grades))

# calculates arithmetic mean
result = sum(positive_grades) / len(positive_grades)

# prints result
print(f"Arithmetic mean for grades <> 2.0 is {result:.2f}")
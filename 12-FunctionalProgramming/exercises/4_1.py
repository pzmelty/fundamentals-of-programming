# list of employees
employees = ["SMITH Lucy", "JONES Janet", "LEE Jerry",
             "JACKSON Peter", "JOHNSON Rick",
             "LEWIS Terry", "CLARKE Robin"]

# filters employees whose surnames start with J
emp_J = list(filter(lambda e: e[:1] == "J", employees))

# print a list
for employee in emp_J:
    print(employee)
employees = {
                "emp1" : {
                                        "name":"Girish",
                                        "age" : 24,
                                        "dept" : "SALES"
                                        },
                "emp2" : {
                                        "name" : "Charan",
                                        "age": 42,
                                        "dept": "IT"
                                        },
                "emp3": {
                                        "name":"manu",
                                        "age": 53,
                                        "dept":"AI"
                                        },
    }


'''
for emp in employees:
    print(employees.get(emp))


for emp in employees:
    print(employees[emp])

for emp in employees.values():
    print(emp)
'''


for emp in employees.values():
    print(emp.get("name"))

print("\n########################################\n")


for emp in employees:
    print(employees.get(emp).get("name"))


print("\n########################################\n")


for emp in employees.values():
    if emp.get("age") %2 ==0:
        print(emp.get("dept"))

print("\n########################################\n")

for emp in employees.values():
    print(emp)

print("\n########################################\n")

for emp in employees.values():
    if emp.get("age") > 50 :
        emp.setdefault("pension",200000)
    print(emp)


print("\n########################################\n")

for emp in employees.values():
    print(emp)

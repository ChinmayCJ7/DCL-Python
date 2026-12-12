employees = [
                                        {
                                        "name":"Girish",
                                        "age" : 24,
                                        "dept" : "SALES"
                                        },
                                        {
                                        "name" : "Charan",
                                        "age": 42,
                                        "dept": "IT"
                                        },
                                        {
                                        "name":"manu",
                                        "age": 53,
                                        "dept":"AI"
                                        },
]


print(employees)


for emp in employees:
    print(emp["name"])
'''
for emp in employees:
    emp.insert({"name":"rango","age":99,"dept":"insurance"})
print(emp)

'''
emp4 ={"name":"rango","age":99,"dept":"insurance"}

employees.append(emp4)
print(employees)


for emp in range(-1,-5,-1):
    print(employees[emp]["name"])
    

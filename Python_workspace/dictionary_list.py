company = {
    'name' : ["Array", "Ben","Chad"],
    'id' : [1, 2, 3],
    'depts': ["HR","SALES","IT"],
    'salaries' : [9100, 72000, 45000]

}


for i in company.values():
    print(i)

    
print("\n########################################\n")


for i in company:
    print(company[i][1])


print("\n########################################\n")


for i in company.get("depts"):
    print(i)
    

class Employee:
    company="XYZ"
    ceo="SheruBhai"
    location="Jungalmania"

    @classmethod                    #decorator is mandatory
    def display(cls):
        print(cls.company)
        print(cls.ceo)
        print(cls.location)

    @classmethod
    def change_company(cls,NewCompany):
        cls.company= NewCompany

    def __init__(self,name,eid,salary):
        self.name=name
        self.eid=eid
        self.salary=salary

    def show_emp_details(self):
        print(self.name,self.eid,self.salary )


    def deduct_sal(self,newsalary):
        self.salary=self.salary - newsalary

    @staticmethod
    def salary_reimburese(monthlysalory,workedday,totalday=30):
        return(monthlysalory/totalday)*workedday










Employee.display()
Employee.change_company("ABC")
Employee.display()




e1=Employee("Abhi",1,10000)
e2=Employee("zack",4,100000)

e1.show_emp_details()
e2.show_emp_details()


e2.deduct_sal(50000)
e2.show_emp_details()

print(Employee.salary_reimburese(30000,15,31))
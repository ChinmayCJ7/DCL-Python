# class Studend:
#     def __init__(self):  #if n para
#         print("constructor executed",self)
#         self.name="Chinmay"
#         self.rollno=29

# s1 = Studend()               #n-1 arguments during object creation
# s2 = Studend()               #n-1 arguments during object creation
# s3 = Studend()               #n-1 arguments during object creation

# print(s1.__dict__)
# print(s2.__dict__)
# print(s3.__dict__)


class Student:
    def __init__(self,name, rollno):
        self.name=name
        self.rollno=rollno

s1= Student("chinmay",29)
s2= Student("chandan",43)
s3= Student("jeevan",30)

print(s1.__dict__)
print(s2.__dict__)
print(s3.__dict__)



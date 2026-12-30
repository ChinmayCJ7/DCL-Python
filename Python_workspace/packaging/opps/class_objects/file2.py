class Student:
    trainer = "Deepa"
    classroom = 501
    subject = "SQL"


Student.institute = "DCL"
Student.location = "BTM-Layout"

print(Student.__dict__)
print(Student.trainer)

Student.trainer= "Chethan"
print(Student.trainer)

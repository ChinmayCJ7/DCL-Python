'''
username = str(input("enter user name"))
password = str(input("enter password"))


if username == "dcl":
    print("Username is Correct")
    if password == "dcl@123":
        print("Login Successful")
    else:
        print("password is incorrect")
else:
    print("username is incorrect")
'''


age = int(input("enter age"))


if  age>=0 and age >= 18:
    print("Minor")
    if age >=0 and age <= 13:
        print("Child")
    else:
        print("Teenage")

        if age>18:
            print("Adult")
            if age>18 and age <= 60:
                print("working Adult")
            else:
                print("Senior Citizen")

else:
    print("invalid age")

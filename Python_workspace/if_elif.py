marks=int(input("Enter the marks : "))

if marks >= 90 and marks <=100:
    print("Grade O")
elif marks >=80 and marks <=90:
    print("Grade A")
elif marks >=65 and marks <=80:
    print("Grade  B")
elif marks >=45 and marks <=65:
    print("Grade C")
elif marks >=35 and marks <=45:
    print("Grade D")
elif marks >=0 and marks <=35:
    print("Grade F")
else:
    print("Invalid")

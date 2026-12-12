
'''
num = int(input("Enter weekday number : "))

match num:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7|0:
        print("sunday")
    case _:
        print("invalid week number")

'''


st = str(input("Enter weekday number : "))

match st:
    case "S":
        print("Save")
    case "C":
        print("copy")
    case "V":
        print("Paste")
    case "X":
        print("Cut")
    case "Z":
        print("Undo")
    case "Y":
        print("Redo")
    case _:
        print("invalid number")

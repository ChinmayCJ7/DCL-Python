colour = "purple"
name= "chrysanthamum"


def display(showname):
    print(f"{name} flowers which is {colour} was displayed during Annual {showname}")


display("LalBagh Exhibition")


print("\n------------------------------\n")


value = 20
b = 1

def increment():
    global value
    value +=1
    #b = 1
    print(value)

   
increment()
    
print(value)
print(b)

a = 100
b = 600
def show():
    global a,b
    a = a + 50
    b = b + 70
    print(a)
    print(b)

show()
print("\n-----------\n")


print(a)

g = 500

def outer():
    a = 10
    def inner():
        global g
        nonlocal a
        g = g +50
        print(g)
    inner()
outer()

def outer1():
    print("outer function body")

    def inner1():
        print("inner function body")
    return inner1
fun = outer1()
fun()
fun()
fun()

def counter():
    count = 0
    def increment():
        nonlocal count
        count=count + 1
        print(count)
    increment()
counter()

def counter():
    count = 0
    def increment():
        nonlocal count
        count=count + 1
        print(count)
    return increment
fun = counter()
fun ()
fun()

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
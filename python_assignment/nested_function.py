def outer():
    a  = 10
    def inner():
        print(a)
    inner()
    print(a)
outer()

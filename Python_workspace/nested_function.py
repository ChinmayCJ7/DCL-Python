def outer():    #outer function declaration
    print("inside outer function")
    def inner(): # inner function declaration
        print("inside inner function")
    inner()
    inner()
    inner()
outer()

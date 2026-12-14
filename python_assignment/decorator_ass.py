
def decorator(fun):
    def wrapper():
        print("Choose a cake box")
        fun()
        print("lable added to the gift")
    return wrapper


def cake():
    print("Milk cake Selected")


present = decorator(cake)

present()
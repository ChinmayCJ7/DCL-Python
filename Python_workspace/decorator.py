
def decorator(fun):                                 #outerfunction / higherorder function
    def wrapper():                                  #WRAPPER CONTAINS DECOTOATOR 
        print("golden color paper chosen")
        fun()
        print("lable added pt this gift")
    return wrapper                                  #functionn shud returned inner function
def gift():                                         #this is to be decorarted
    print("watch is the gift")


hello = decorator(gift)

hello()


#example 2


def decorator(fun):                                 #outerfunction / higherorder function
    def wrapper(*args, **kwargs):                                  #WRAPPER CONTAINS DECOTOATOR 
        print("golden color paper chosen")
        fun(args, kwargs)
        print("lable added to this gift")
    return wrapper                                  #functionn shud returned inner function

@decorator
def gift(args, kwargs):                                         #this is to be decorarted
    print(args, kwargs)


#gift = decorator(gift)

gift("rolex","silver", 190000, model ="Ocean", Size ="M")



'''
 example 3

 decorator --use @
 
 login
 sigin 
 register
 '''

def decorator(fun):
    def wrapper():
        print("start")
        fun()
        print("stop\n")

    return wrapper

@decorator
def login():
    print("login successful")

@decorator
def sigin():
    print("sigin successful")

@decorator
def register():
    print("register successful")

login()

sigin()

register()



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
'''
Calling a Lambda Function

Approach 1 --- Assingn to Variable
Approach 2 --- Direct Call
'''


#Approach 1
fun = lambda a,b:a+b
print(fun(10,20))

fun = lambda n:n%2 == 0 
print(fun(10))


#Approch 2

print((lambda a,b:a+b)(10,20))

print((lambda n:n%2==0)(4))




# def square(n):
#     return n**2


def transform(fun,col):
    nl=[]
    for i in col:
        result = fun(i)
        nl.append(result)
    return nl


l = [10,20,30,40]

# print(transform(square,l))

print(transform(lambda n:n**2,l))  # using of lambda bucause to reduse of crating function
from functools import reduce

l = [10,20,30,40,50]

print(reduce(lambda a,b: a+b,l))
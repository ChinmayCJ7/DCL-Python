'''
def display():
    yield 10
    yield 20
    yield 30
    yield 40

gen_obj = display()

print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
'''

def display():
    value = 1
    yield value

    value+=2
    yield value**2

    value *= 3
    yield value+4

    value -=1
    yield value

gen_obj = display()

'''print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))'''

for i in gen_obj:
    print(i)

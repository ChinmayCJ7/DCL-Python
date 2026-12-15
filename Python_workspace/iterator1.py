l = ['amy','Ben','chod']

itr_obj= iter(l)

#print(next(itr_obj))
#print(next(itr_obj))
#print(next(itr_obj))


for i in iter(l):
    print(i)

for i in itr_obj:
    print(i)

print(tuple(itr_obj))
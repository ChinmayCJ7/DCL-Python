'''

list1 =[]
print(list1)
list1.append(10)
print(list1)
list1.append(20)
print(list1)



#list1.append(30,40)
#print(list1)



print("2) insert")

#   0  1  2 
l2=[30,40,70]
l2.insert(2,100)
print(l2)
l2.insert(-20,30)
print(l2)


print("3) Extend")

list.extend(l2)
print(l1)


l4 =[10,20,30,40]
print(l4)
ele = l4.pop()

print(ele)
print(l4)

print(l4.pop(1))
print(l4)



l5=[11,22,33,44,55]
print(l5)
ele2=l5.pop(2)
print(ele2)
print(l5)


print("====================REMOVE=========")
l6=[20,30,834,30,80,100]
l6.remove(30)
print(l6)

l6.clear()
print(l6)



print("=================SORT==================")
l7=[94,49,71,90]
#l7=[94,49,71,90,"chinmay"] 
print(l7)
ele =l7.sort()
print(l7)


print("----------REVERSE-----------")
ele2 =l7.reverse()
print(ele2)


print("-----------------COUNT------------")
l9=[20,3094,394,92,0]
ele=l9.count(0)
print(ele)


print("------------index-------")
l10=[20,304,40,30,30,30,20,60]
ele=l10.index(304)
print(ele)

ele1=l10.index(30,1,6)
print(ele1)
'''
a=[10,20,90]
b=[30,40,9]
a.extend(b)
print(a)
a.sort()
print(a)

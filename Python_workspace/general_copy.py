l1 = [10,20,30,[40,50]]

'''
l2= l1 #general copy

l1.append(60)

print(l1)
print(l2)
'''
import copy
l2 = copy.copy(l1)

l1.append(60)
print(l1)
print(l2)

print("\n########################################\n")



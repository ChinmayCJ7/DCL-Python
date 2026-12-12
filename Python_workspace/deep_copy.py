import copy
l1 = [10,20,30,[40,50]]
l2 = copy.deepcopy(l1)

l1.append(60)
print(l1)
print(l2)

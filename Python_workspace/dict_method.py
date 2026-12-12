'''d={10:100,20:200,30:300} # setdefault 

print(d[20])

d[20]=900

print(d)


d1 = {}

d1.setdefault(2,20.4)
d1.setdefault(3)

print(d1)


# update

print("-------")

d2={1:10,2:20}
d3={3:30,4:40}
d2.update(d3)
print(d2)

#Get

d4={3:33,4:44}
print(d4.get(4))
print(d4.get(8))



d5={5:55,6:66}
print(d5.pop(5))
print(d5)


#popitem

d6={2:39,5:99,6:23}
item =d6.popitem()
print(item)
print(d6)


d6={}
item =d6.popitem()
print(item)
print(d6)


# clear

d7={2:39,5:99,6:23}
print(d7.clear())
print(d7)




# keys
d7={2:39,5:99,6:23}
keys_list=d7.keys()
print(keys_list)



d7={2:39,5:99,6:23}
values_list=d7.values()
print(values_list)

'''

d7={2:39,5:99,6:23}

items_list=d7.items()
print(items_list)

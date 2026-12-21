l = [10,20,30,40]

nl = {i :i**2 for i in l }
print(nl)

subjects = ["Physics", "Chem", "bio", "maths"]

sub = {i : len(i) for i in subjects}
print(sub)

lis = [12,60, 90, 80, 75, 14]

l = {i : "Divisible" for i in lis if i%3==0 and i%10 ==0 }
print(l)



names = ["mr alex", "ms amy", "mr ben", "ms eline"]
nd = {i[3:]: "mail" if i.startswith("mr") else "femail" for i in names}
print(nd)

Students = {"Any" : 75, "Ben" : 90 ,"chod" : 32}


result ={i :"pass" if Students[i]>35 else "fail" for i in Students}

print(result)
'''print("Start")
for i in range (1,5,1):
    print(i)
else:
    print("else block")
print("Stop")


print("Start")
for i in range (1,5,1):
    if i == 3:
        break
    print(i)
else:
    print("else block")
print("Stop")
'''

l = [12,23,43,13,26,83,92]

for i in l:
    if i==23:
        print("roll number 23 found")
        break
else:
    print("roll number 23 NOT found in the list")

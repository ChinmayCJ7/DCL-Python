'''
main = ["Dose", "puri", "Chapatti"]
side = ["chutney","Sambhar","palya"]

for i in main:
    for j in side:
        print(i," --> ",j)
'''

for i in range(6,9):
    for j in range(5,8):
        #print(i," X" ,j ,"=", i*j)
        print(f" {i} X  {j} = {i*j}")

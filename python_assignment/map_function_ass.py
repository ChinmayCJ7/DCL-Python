'''
when to use Map function
- 
'''


name = ['Amy', 'Barry', 'Kevin']

print(list(map(lambda name: name.upper(),name)))

print(list(map(lambda name: "Dr."+ name,name)))
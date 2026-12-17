players = ['Nissanka', 'Malinga' ,'Hasaranga', 'Tharanga']

print(list(filter(lambda name : name.endswith('nga'),players)))

print(list(filter(lambda name : 'ara' in name,players))) # membership operator
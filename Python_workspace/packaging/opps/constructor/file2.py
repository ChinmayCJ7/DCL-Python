class Heroine:
    def __init__(self,name,age,language):
        self.name=name
        self.age=age
        self.language=language

h1=Heroine("mamitha biju", 28, "malayalam")
h2=Heroine("radika pandit", 28, "kannada")
h3=Heroine("rachitharam", 30, "kannada")

print(h1.__dict__)
print(h2.__dict__)
print(h3.__dict__)
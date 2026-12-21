names = ["Mr Alex", "Ms Amy", "Mr Ben", "Ms Eline"]


nl = [n.replace("Mr", "Handsome") if n.startswith("Mr") else n.replace("Ms","Beautiful") for n in names]

print(nl)


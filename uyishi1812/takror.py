n = int(input("son = "))
sonlar = []
for i in range(n):
    son = int(input(" son =  "))
    sonlar.append(son)
counter = []
for son in sonlar:
    if sonlar.count(son) > 1 and son not in counter:
        counter.append(son)

if len(counter) > 0:
    print("takror son: ", counter)
else:
    print("takrorlanmadi")
yigindi = 0
soni=0
while True:
    son = int(input("son kiriting (0 - toxtatish): "))
    if son == 0:
        break
    yigindi += son
    soni+=1
print("yigindi: ", yigindi)
print("soni:", soni)
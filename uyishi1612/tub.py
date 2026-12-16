son = int(input("son kiriting:"))
if son <= 1:
    print("tub son emas")
else:
    for i in range(2, son):
        if son % i == 0:
            print("tub son emas")
            break
    else:
        print("tub son")
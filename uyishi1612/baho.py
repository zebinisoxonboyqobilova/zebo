ball=int(input("ballni kiriting:"))
if ball < 0 or ball >100:
    print("xato ball")
elif ball>=90:
    print("5 baho")
elif ball >=70:
    print("4 baho")
elif ball <= 50:
    print("3 baho")
else:
    print("2 baho")
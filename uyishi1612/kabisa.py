yil = int(input("yilni kiriting:"))
if yil%400 == 0:
    print("kabisa yili")
elif yil%100 == 0:
    print("kabisa yili emas")
elif yil%4 == 0:
    print("kabisa yili")
else:
    print("kabisa yili emas")
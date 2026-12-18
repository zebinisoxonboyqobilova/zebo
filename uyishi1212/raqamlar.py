son=int(input("uch xonali son kiriting: "))
birlik = son%10
onlik = son // 10 % 10
yuzlik = son // 10
yigindi = birlik + onlik + yuzlik
teskari = birlik*100 + onlik*10 + yuzlik

print("raqamlar yigindisi: ", yigindi)
print("teskarisi: ", teskari)
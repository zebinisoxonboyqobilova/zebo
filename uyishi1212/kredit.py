summa = float(input("kredit summasini kiriting: "))
foiz = float(input("yillik foiz: "))
oylar = int(input("nechi oy tolash: "))

jami = summa + summa*foiz/100
oylik = jami/oylar

print("kredit summasi: ", summa)
print("yillik foiz: ", foiz)
print("oylar soni: ", oylar)
print("jami summa: ", jami)
print("oylik tolov: ", oylik)
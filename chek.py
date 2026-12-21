nom = input("nomini kiriting")
narx = float(input("narxini kiriting"))
son = int(input("sonini kiriting"))


nom2 = input("nomini kiriting")
narx2 = float(input("narxini kiriting"))
son2 = int(input("sonini kiriting"))
pul = float(input("pul bering"))



umumiy = narx * son + narx2 * son2



chegirma = ((umumiy*10)/100)
print("chegirma:", chegirma)

jami = pul - chegirma
qaytim = pul - jami

print("qaytim:", qaytim)

print(f"jami summa {jami: .2f}")

print(f"korzinkadan 11.12.2026 sanada {jami} som xarid boldi")

gap = input("gap: ")
unlilar = "aeiou"
for harf in unlilar:
    print(harf, ":", gap.lower().count(harf))
ishlatilmagan = []
for harf in unlilar:
    if harf not in gap.lower():
        ishlatilmagan.append(harf)
    print("ishlatilmagan unlilar: ", ishlatilmagan)

    
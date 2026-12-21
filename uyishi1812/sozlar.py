gap1 = input("gap1: ")
gap2 = input("gap2: ")

matn1 = set(gap1.lower().split())
matn2 = set(gap2.lower().split())

natija = matn1^matn2
print("natija", sorted(natija))
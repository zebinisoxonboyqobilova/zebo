# # # def taksi(km, tun = False):
# # #     return km*2500+6000 if tun = False else (km*2500+6000)*1.2:
# # # print(taksi(4))
# # # print(taksi(4, tun=True))

# # def daraja(a,n):
# #     if n == 0:
# #         return 1
# #     return a*daraja(a,n-1)
# # print(daraja(2,3))

# royxat = ["Vali","Aziza","Al"]

# top = sorted(royxat, key=lambda s: s[-1])
# print(top)
def teskari(s):
    return s[-1]+teskari(s[:-1])
print(teskari(3))
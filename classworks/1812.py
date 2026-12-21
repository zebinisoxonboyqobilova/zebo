# # # # ls = []
# # # # for i in range(6):
# # # #     son = int(input("son kiriting: "))
# # # #     ls.append(son)

# # # # uzunligi = len(ls)
# # # # print("uzunligi: ", uzunligi)
# # # # print(set(ls))
# # # son = int(input("nechtadur son kiriting:"))
# # # ls = []
# # # for i in range(son):
# # #     n = int(input("son kiriting: "))
# # #     ls.append(n)

# # # print(set(ls))
# # # counter = 0

# # # for i in ls:
# # #     counter = 0
# # #     for j in ls:
# # #         if i == j:
# # #             counter += 1
# # #     if counter == 1:
# # #         print("takrorlanuvchi bor")

# # son1 = {1,3,4,5}
# # son2 = {6,5,8,9}

# # print("birlashma: ", son1|son2)
# # print("kesishma: ", son1&son2)
# # print("ayirma: ", son1-son2)
# # print("simmetrik ayirma: ", son1^son2)

# guruh1 = {"zebo", "maryam", "charos"}
# guruh2 = {"zebo", "miyassar", "jojo"}
# print("ikkitasida bor talaba:", guruh1&guruh2)

a = {2,5,7}
b = {5,9,0}
c = {6,5,8}
print("hammasida bor element: ", a&b&c)
print("faqat a da bor elementlar", a-b-c)
print("faqat b da bor element", b-a-c)
print("faqat c da bor element", c-a-b)
kitob = {
    "ali": "989556565",
    "vali": "564544448",
    "lola": "9899898979",
}
natija = sorted(kitob.items(), key = lambda p: len(p[0]))
print(natija)
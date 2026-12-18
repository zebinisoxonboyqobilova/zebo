masofa = float(input("masofani kiriting: "))
soat = int(input("vaqtni kiriting: "))
daqiqa = int(input("daqiqa: "))

vaqt = soat + daqiqa / 60
tezlik_km = masofa/vaqt
tezlik_ms = tezlik_km/3.6

print("tezlik km/soat: ", tezlik_km)
print("tezlik m/s: ", tezlik_ms)
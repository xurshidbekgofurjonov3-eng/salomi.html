def tezlikni_olchash(masofa,vaqt):
    if vaqt <0:
        return"Xatolik: Vaqt 0 dan katta bo'lishi kerak!"
    tezlik = masofa / vaqt
    return tezlik

s = float(input("Masofani kiriting (km):" ))
t = float(input("Vaqtni kiritng (soat):" ))

natija = tezlikni_olchash(s,t)
print("Tezlik:", natija)
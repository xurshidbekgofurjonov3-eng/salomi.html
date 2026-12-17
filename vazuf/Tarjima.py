# Sozlar = {
#     "Snow:" "Qor",
#     "Apple:" "Olma",
#     "Car:" "Moshina", 
#     "House:" "Uy",
#     "Help:" "Yordam"
#     }

# print(Sozlar)




# # Avval lug'atni e'lon qilamiz
# Sozlar = {"Car": "Cobalt"}

# # Qoshish
# Sozlar["green"] = "yashil"
# print(Sozlar)

# # Ozgartirish
# Sozlar["Car"] = "Bmw"
# print(Sozlar)





# Sozlar = {
#     "Snow:" "Qor",
#     "Apple:" "Olma",
#     "Car:" "Moshina", 
#     "House:" "Uy",
#     "Help:" "Yordam"
#     }

# kalit = input("Qaysi soz tarjimasi kerak:")
# if kalit in Sozlar:
#     print(f"{kalit} - {Sozlar}[kalit]")
# else:
#     print(f"{kalit} - majud emas")




Konstovar = {
    "Kitob":
    "Daftar:"
    "Ruchka:"
    "Qalam:"
    "Marker:"
}

Buyum = input("Buyum kiritintg:")
if Buyum in Konstovar:
    del Konstovar[Buyum]
    print(f"{Buyum} - ochirildi")

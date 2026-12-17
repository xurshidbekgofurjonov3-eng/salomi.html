tezlik = int(input("Tezlik :"))

if tezlik > 70 :
    print(" Qoida buzdingiz")
else :
    print("Oq yol")



son = int(input("IStalgan son kiritng:"))
if son > 0 :
    print(son ** 0.5) 
else:
    print("Musbat son kiritingiz")

kun = input("Kun kiriting:")

if kun ==" Shanba " or  kun =="Yakshanba":
    print("Bugun dam olish kuni")
else:
    print(  "Bugun ish kuni")


ball = int(input("Balilni kiriting"))

if ball < 60:
    print("vazifa qabul qilinmadi")
elif ball <= 70:
    print("XP <= 2")
elif ball <= 85:
    print("XP <= 5")
elif ball <= 94:
    print("XP <= 8")
else:
    print("XP <= 10")


Parol = input("Parolni kiriting:")

if len(Parol) <=8:
    print("Parolingiz kuchsiz, iltimos qayta kiriting")
elif len(Parol) > 20:
    print("Parolingiz juda ham uzun")
else:
    print("Parol muvaffaqiyatli qabul qilindi")
    
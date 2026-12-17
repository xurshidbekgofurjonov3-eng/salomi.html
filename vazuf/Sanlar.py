Sonlar = []
Sonlar.append(int(input("Birinchi sonni kiriting:")))
Sonlar.append(int(input("Ikkinchi sonni kiriting:")))
Sonlar.append(int(input("Uchinchi sonni kiriting:")))
Sonlar.append(int(input("Tortinchi sonni kiriting:")))
Sonlar.append(int(input("Beshichi sonni kiriting:")))

Ortacha = sum(Sonlar) /len (Sonlar)
Eng_katta = max(Sonlar)
Eng_kichik = min(Sonlar)

print("Ro'yxat elementlarinig o'rtacha qiymati: ", Ortacha)
print("Ro'yxat elementlarinig eng katta qiymati: ", Eng_katta)
print("Ro'yxat elementlarinig eng kichik qiymati: ", Eng_kichik)

Value = [Ortacha, Eng_katta, Eng_kichik]
print("Qiymatlar ro'yxati:",Value)
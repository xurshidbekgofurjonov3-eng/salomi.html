class Bank:
    def __init__(self, ism):
        self.ism = ism
        self.balans = 0
        self.tarix = []

    def get_balans(self):
        return f"{self.ism} hisobida {self.balans} so'm bor"

    def pul_qoshish(self):
        miqdor = int(input("Kiritmoqchi bolgan summani kiriting: "))
        self.balans = miqdor + self.balans
        self.tarix.append(f"+{miqdor} so'm qoshildi")
        return f"{self.ism} hissobingizga {miqdor} qo'shildi. Balans: {self.balans}"

    def pul_yechish(self):
        yechish = int(input("Yechmoqchi bolgan summani kiriting: "))
        
        if yechish > self.balans:
            return "Sizning balansingizda yetarlicha pul yoq"
        else:
            self.balans = self.balans - yechish
            self.tarix.append(f"-{yechish} so'm ayirildi")
            return f"{self.ism} hissobingizdan {yechish} yechildi. Balans: {self.balans}"
    def tarix_korish(self):
        if self.tarix:
            return self.tarix
        else:
            return "Sizda tarix mavjud emas."




bank = Bank("Jamshidtoy") 

print(bank.get_balans())
print(bank.pul_qoshish())                                
print(bank.pul_yechish())
for i in bank.tarix:
    print(i)
print(bank.tarix)
         
class Kitob:
     def __init__(self, Nomi, Muallifi, Varogi, Chiqarilgan_yili):
          self.Nomi = Nomi
          self.Muallifi = Muallifi
          self.Varogi = Varogi
          self.Chiqarilgan_yili = Chiqarilgan_yili

kitob1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 195, 1926)
kitob2 = Kitob("Alkimyogar", "Paulo Koelo", 104, 1988)
kitob3 = Kitob("1984", "Jorj Oruell", 164, 1949)

print(kitob1.Nomi, kitob1.Muallifi, kitob1.Varogi, kitob1.Chiqarilgan_yili)
print(kitob2.Nomi, kitob2.Muallifi, kitob2.Varogi, kitob2.Chiqarilgan_yili)
print(kitob3.Nomi, kitob3.Muallifi, kitob3.Varogi, kitob3.Chiqarilgan_yili)


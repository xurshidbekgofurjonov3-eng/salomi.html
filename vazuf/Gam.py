
# class Talaba:
#     def __init__(self,ism,familiya,yosh):
#         self.ism = ism
#         self.familiya = familiya
#         self.yosh = yosh
#         self.kurs = 1

#     def get_fullname(self):
#         return f"Mening ismim {self.ism} familiyam {self.familiya} yoshim {self.yosh}"


# student1 = Talaba("Jonibek","Valiyev",20)
# print(student1.get_fullname())




class Moshina:
    def __init__(self, kompaniyasi, nomi, rangi, yili, narxi):
        self.kompaniyasi = kompaniyasi
        self.nomi = nomi
        self.rangi = rangi
        self.yili = yili
        self.narxi = narxi

    def get_nomi(self):
        return f"Mashina kompaniyasi: {self.kompaniyasi}"

    def get_full_info(self):
        return f"Mashina kompaniyasi: {self.kompaniyasi}, nomi: {self.nomi}, rangi: {self.rangi}, yili: {self.yili}, narxi: {self.narxi}"

Moshina1 = Moshina("Bugatti", "Chiron", "Qora", 1955, 1652222)
Moshina2 = Moshina("BMW", "M5", "Oq", 1875, 258659)
Moshina3 = Moshina("Mercedes", "S-Class", "Kulrang", 1870, 200400)

print(Moshina1.get_nomi())
print(Moshina1.get_full_info())
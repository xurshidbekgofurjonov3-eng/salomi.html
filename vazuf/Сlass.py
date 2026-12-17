# class Students:
#     def __init__(self,id,parol,kumush):
#         self.id = id
#         self.parol = parol
#         self.kumush = kumush
# fn11 = Students(7777,1811,10000)
# print(fn11.id)


# class Meva:
#     def __init__(self,nomi,narxi,rangi):
#         self.nomi = nomi
#         self.narxi = narxi
#         self.rangi = rangi
# toplam = Meva("anor",10000,"qizil")
# narxu= Meva("banan",20000,"Sariq")
# color = Meva("olma",30000,"yashil")
# print(toplam.nomi)
# print(narxu.narxi)
# print(color.rangi)



class Avtomobil:
    def __init__(self,rusumi,rangi,yili,davlati,narxi):
        self.rusumi = rusumi
        self.rangi = rangi
        self.yili = yili
        self.davlati = davlati
        self.narxi = narxi
Model1 = Avtomobil("Bmw","qora",2025,"Germaniya",200000)
Model2 = Avtomobil("Mers","qora",2024,"Germaniya",150000)
Model3 = Avtomobil("Lamborgini","qizil",2026,"Italiya",170000)
Model4 = Avtomobil("Cobalt","oq",2025,"O'zbekiston",146100000)
Model5 = Avtomobil("Malibu","qora",2024,"O'zbekiston",375000640 )

print(Model1.rusumi)
print(Model2.rangi)
print(Model3.yili)
print(Model4.davlati)
print(Model2.narxi)


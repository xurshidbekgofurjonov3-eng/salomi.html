
topshiriqlar = [
    "Darslarni tayyorlash",
    "Kitob o'qish",
    "Sport bilan shug'ullanish",
    "Xonani tozalash"
]

bajarilganlar = []

for topshiriq in topshiriqlar:
    javob = input(f"'{topshiriq}' Topshirigi bajarildimi? (ha/yoq):  ")
    if javob == "ha":
        bajarilganlar.append(topshiriq)
print("Bajarilgan topshiriqlar:",bajarilganlar)

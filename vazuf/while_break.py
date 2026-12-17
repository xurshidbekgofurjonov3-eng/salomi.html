#birinchi masala
ism = input("")
print(f"Salom, {ism}!")


#Ikkinchi masala
ism = input("")
yosh = input("")
print(f"{ism} - {yosh} yoshda")


#uchinchi masala
nom = input("")
print(len(nom)) 


#tortinchi masala
a = int(input())
b = int(input())
print(a+b)


#beshinchi masala
son = int(input())
if son <=0:
    print(False)
else:
    print(True)



#oltichi masala
son = int(input())
if son > 0:
    print("Musbat")
elif son < 0:
    print("Manfiy")
else:
    print("Nol")


#yetichi masala
sonlar = int(input())
son = int(input())
print(son)


#sakkizinchi masala
n = int(input())
royxat = []

for _ in range(n):
  royxat.append(int(input()))
  
print(len(royxat))


#toqqizinchi masala
n = int(input())
yigindi = 0
for i in range(1, n + 1):
    print(i)


#onichi masala
son = 1
n = int(input())
while son <= n:
    print(son)
    son += 1
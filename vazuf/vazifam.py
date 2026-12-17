import datetime as dt  
import time

bugun = dt.date.today()          
kun = int(input("Tugulgan kuningizni kiriting:"))  
oy = int(input("Tugulgan oyingizni kiriting:")) 


song = dt.date(bugun.year,oy,kun)


if song < bugun:
    song = dt.date(bugun.year+1,oy,kun) 

farq = song - bugun

if farq.days == 0:
    print("Tug'ilgan kuningiz bilan! Bugun sizning kuningiz!")
else:
    print(f"Tug'ilgan kuningizga {farq.days} kun qoldi.")
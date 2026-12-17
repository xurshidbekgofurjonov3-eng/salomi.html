# import datetime as dt 

# sana = dt.datetime.now()

# print(sana.date())
# print(sana.time())
# print(sana.hour)
# print(sana.minute)
# print(sana.second)



import datetime as dt  
import time

bugun = dt.date.today()          
Tugulgan_kun = dt.date(1987,12,25)   
farq =  bugun - Tugulgan_kun         
print(farq)                      
print(f"Tugulgan_kun {farq.days} kun qoldi")

son =int(input("Son kiriting:"))
for i in range(son,-1 , -1):
    print(i)
    time.sleep(1) 
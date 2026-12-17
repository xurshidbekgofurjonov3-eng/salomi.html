# sonlar = [1,4,2,7,6,9,12,10,13,15,17,]

# for son in sonlar:
#     if son % 2  == 0:
#         print(f"{son} - juft son")
#     else:
#         print(f"{son} - toq son")


yoshlar = [12,8,9,11,15,10,13,12,14,9,11,8]
teens = []
kids = []


for yosh in yoshlar:
    if yosh > 12:
        teens.append(yosh)
    else:
        kids.append(yosh)

print(teens)
print(kids)



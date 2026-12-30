num=[10,20,40,30,10,40,603,30]
unique=[]
for i in num:
    if i not in unique:
        unique.append(i)
print(unique)
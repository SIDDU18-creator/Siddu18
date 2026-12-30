num1=[10,20,40,30,10,40,603,30]
unique1=[]
num2=[50,60,30,20,10,50,70]
unique2=[]
common=[]
for i in num1:
    if i not in unique1:
        unique1.append(i)
for i in num2:
    if i not in unique2:
        unique2.append(i)
for i in num1:
    if i in num2:
        if i not in common:
            common.append(i)
print(common)
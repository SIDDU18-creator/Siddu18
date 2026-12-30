num1=[1,2,2,3,4]
num2=[3,4,4,5,6]
result=[]
for i in num1:
    if i not in result:
        result.append(i)
for i in num2:
    if i not in result:
        result.append(i)
print("Union:",result)
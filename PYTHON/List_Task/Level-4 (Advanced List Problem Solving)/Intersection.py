num1=[1,2,2,3,4,5]
num2=[2,2,3,4,4]
result=[]
for i in num1:
    if i in num2:
        result.append(i)
        num2.remove(i)
print("Intersection:",result)
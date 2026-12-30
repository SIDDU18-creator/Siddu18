list1=[10,20,40,30,60,40,90]
list2=[9,50,30,20,50]
result=[]
for i in list1:
    if i not in list2:
        result.append(i)
print("Result:",result)
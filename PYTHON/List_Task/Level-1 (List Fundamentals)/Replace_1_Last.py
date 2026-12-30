l1=[1,2,3,4,5,6,7,8,9]
print("Before replacing:")
print(l1)
print("After replacing:")
last=len(l1)-1
l1[last],l1[0]=l1[0],l1[last]
print(l1)
num1=int(input("Enter num1:"))
num2=int(input("Enter num2:"))
temp=0
print("Before Swapping",num1,num2)
temp=num1
num1=num2
num2=temp
print("After Swapping",num1,num2)
print("We can swap two or more numbers easily without third variable")
num2,num1=num1,num2
print(num1,num2)
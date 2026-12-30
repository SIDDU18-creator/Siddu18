a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if a<b and a<c:
    print(a," is smaller")
elif b<a and b<c:
    print(b," is smaller")
else:
    print(c," is smaller")
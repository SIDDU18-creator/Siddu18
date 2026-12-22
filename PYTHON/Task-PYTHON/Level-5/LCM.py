a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
x=a
y=b
while(b!=0):
    a,b=b,a%b
lcm=(x*y)//a
print("LCM:",lcm)
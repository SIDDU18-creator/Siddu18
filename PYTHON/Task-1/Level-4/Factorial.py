num=int(input("Enter a numbers:"))
factorial=1
for i in range(1,num+1):
    if num==0:
        print(factorial)
    else :
        factorial*=i
print(factorial)

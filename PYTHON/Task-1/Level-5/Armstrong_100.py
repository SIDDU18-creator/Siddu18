for n in range(1,1001):
    temp=n
    sum=0
    digits=len(str(n))
    while(temp>0):
        r=temp%10
        sum=sum+(r**digits)
        temp=temp//10
    if(sum==n):
        print(n)
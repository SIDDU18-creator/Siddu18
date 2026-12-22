for n in range(1,1001):
    temp=n
    rev=0
    while(temp>0):
        r=temp%10
        rev=rev*10+r
        temp=temp//10
    if(n==rev):
        print(n)
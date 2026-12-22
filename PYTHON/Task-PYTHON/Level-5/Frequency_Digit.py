n=int(input("Enter a number:"))
for i in range(10):
    count=0
    temp=n
    while(temp>0):
        if(temp%10==i):
            count=count+1
        temp=temp//10
    if(count>0):
        print(i,"=",count)
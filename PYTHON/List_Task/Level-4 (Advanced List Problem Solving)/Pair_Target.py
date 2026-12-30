num=[2,4,3,5,7,8,1]
target=int(input("Enter target value:"))
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]+num[j]==target:
            print(num[i],":",num[j])
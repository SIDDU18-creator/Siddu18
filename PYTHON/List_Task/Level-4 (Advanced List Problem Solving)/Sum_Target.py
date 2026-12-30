num=[1,2,3,4,5]
target=5
for i in range(len(num)):
    total=0
    for j in range(i,len(num)):
        total+=num[j]
        if total==target:
            print(num[i:j+1])
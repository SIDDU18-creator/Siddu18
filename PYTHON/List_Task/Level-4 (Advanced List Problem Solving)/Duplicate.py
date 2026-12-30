num=[1,2,3,4,2,5]
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]==num[j]:
            print("Duplicate number:",num[i])
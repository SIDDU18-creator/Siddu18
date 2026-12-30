num=[4,5,1,2,1,4,5]
for i in range(len(num)):
    count=0
    for j in range(len(num)):
        if num[i]==num[j]:
            count+=1
    if count==1:
        print("First non-repeating element:",num[i])
        break
num=[-2,1,-3,4,-1,2,1,-5,4]
maximum=num[0]
for i in range(len(num)):
    total=0
    for j in range(i,len(num)):
        total+=num[j]
        if total>maximum:
            maximum=total
print("Maximum sum:",maximum)
num=[1,2,3,2,4,5,6,1,2]
count=1
maximum=1
for i in range(len(num)-1):
    if num[i]<num[i+1]:
        count+=1
    else:
        count=1
    if count>maximum:
        maximum=count
print("Longest increasing run:",maximum)
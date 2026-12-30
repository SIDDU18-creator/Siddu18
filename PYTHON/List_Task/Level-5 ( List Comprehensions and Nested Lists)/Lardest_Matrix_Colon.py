num=[[1,5,3],[4,2,6],[7,8,9]]
for i in range(len(num[0])):
    maximum=num[0][i]
    for j in range(len(num)):
        if num[j][i]>maximum:
            maximum=num[j][i]
    print("Largest:",maximum)
num=[[1,2,3],[4,5,6],[7,8,9]]
result=[]
for i in range(len(num[0])):
    row=[]
    for j in range(len(num)):
        row.append(num[j][i])
    result.append(row)
print(result)
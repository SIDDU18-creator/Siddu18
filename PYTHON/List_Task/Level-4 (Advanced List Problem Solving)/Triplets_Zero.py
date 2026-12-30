num=[-1,0,1,2,-2,3]
for i in range(len(num)):
    for j in range(i+1,len(num)):
        for k in range(j+1,len(num)):
            if num[i]+num[j]+num[k]==0:
                print(num[i],":",num[j],":",num[k])
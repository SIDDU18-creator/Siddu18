num=[4,5,1,2,1,4,5]
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]==num[j]:
            print("First repeating element:",num[i])
            break
    else:
        continue
    break
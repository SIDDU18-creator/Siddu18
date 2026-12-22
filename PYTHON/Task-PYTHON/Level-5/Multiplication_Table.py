num=int(input("Enter a number of tables:"))
for i in range(1,num+1):
    for j in range(1,21):
        print(i,"X",j,":",i*j)
    print()
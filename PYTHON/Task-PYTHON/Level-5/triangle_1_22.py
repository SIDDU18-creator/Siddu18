rows=int(input("Enter number of rows:"))
rows=abs(rows)
for i in range(1,rows+1):
    for j in range(i):
        print(i,end="")
    print()
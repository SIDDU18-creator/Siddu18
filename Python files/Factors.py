Number=int(input("Enter a Number:"))
factors=[]
non_factors=[]
for i in range(1,Number+1):
    if Number%i==0 :
        factors.append(i)
    else :
        non_factors.append(i)
print(factors)
print(non_factors)
        
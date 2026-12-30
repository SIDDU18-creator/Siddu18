l=[1,24,3,54,75,84,64,6887,7645,985]
user=int(input("Enter a number:"))
count=0
g=[]
for i in l:
    if i>user:
        g.append(i)
        count+=1
print("They are",count,"Greater values in the list")
print("Greater values than",user,"in list:")
print(g)
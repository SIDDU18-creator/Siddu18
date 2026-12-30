list1=[10,40,50,20,70,30,90]
list2=[60,80,110,130,120,100]
merge=[]
n=len(list1)
for i in range(n):
    for j in range(n-1):
        if list1[j]>list1[j+1]:
            list1[j],list1[j+1]=list1[j+1],list1[j]
n2=len(list2)
for i in range(n2):
    for j in range(n2-1):
        if list2[j]>list2[j+1]:
            list2[j],list2[j+1]=list2[j+1],list2[j]
print("List 1:",list1)
print("List 2:",list2)
merge=list1+list2
n3=len(merge)
for i in range(n3):
    for j in range(n3-1):
        if merge[j]>merge[j+1]:
            merge[j],merge[j+1]=merge[j+1],merge[j]
print("Merge sorted list:",merge)


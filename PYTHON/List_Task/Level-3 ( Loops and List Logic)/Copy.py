num=[1,2,3,78,18,53,97,35,67]
copy_num=[]
for i in num:
    copy_num.append(i)
print("Original List:",num)
print("Its ID:",id(num))
print("Copy List:",copy_num)
print("Its ID:",id(copy_num))


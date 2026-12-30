num=[1,2,34,4,-1,-3,6,-4,6,-7,4,7,1,-9]
print("Before modifying:",num)
for i in num:
    if i<0:
        num.remove(i)
        num.insert(0,i)
print("After Modifying:",num)
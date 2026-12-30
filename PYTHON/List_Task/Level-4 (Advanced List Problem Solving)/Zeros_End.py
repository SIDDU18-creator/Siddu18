num=[1,2,3,4,0,6,0,1,4,0,2,4,60,0]
print("Before modifying:",num)
for i in num:
    if i==0:
        num.remove(i)
        num.append(i)
print("After modifying:",num)
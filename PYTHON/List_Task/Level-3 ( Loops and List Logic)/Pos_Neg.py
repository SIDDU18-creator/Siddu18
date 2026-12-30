l=[-5,-4,-3,0,2,6,-1,-6,4,3,7,0,4,-4,0,6,0,-2,-1,0,1,2,3,4]
pos=[]
neg=[]
zero=[]
for i in l:
    if i>0:
        pos.append(i)
    elif i<0:
        neg.append(i)
    else:
        zero.append(i)
print("Zeros:",zero)
print("Positive:",pos)
print("Negative:",neg)
total=0
usage=[]
for i in range(1,8):
 units=float(input("Enter electricity usage for day "+str(i)+":"))
 usage.append(units)
 total+=units
average=total/7
maximum=max(usage)
print("Total Usage:",total,"units")
print("Average Usage:",average,"units")
print("Maximum Usage:",maximum,"units")
days=int(input("Enter late-return days:"))
if days<=0:
 print("Fine: 0")
elif days<=5:
 print("Fine:",days*2)
elif days<=10:
 print("Fine:",days*5)
else:
 print("Fine:",days*10)
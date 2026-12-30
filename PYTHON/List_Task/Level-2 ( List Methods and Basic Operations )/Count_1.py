l=["Siddu",229,"DCME",18,"H",229]
item=input("Enter Element to find its count:")
print("Select a option for datatype:")
print("\n 1.Int \n 2.String \n 3.float \n 4.Bool")
dt=int(input("Enter:"))
if dt==1:
    i=int(item)
    print("It count is :",l.count(i))
elif dt==2:
    print("It count is:",l.count(i))
elif dt==3:
    i=float(item)
    print("It count is:",l.count(i))
elif dt==4:
    i=bool(item)
    print("It count is:",l.count(i))
else:
    print("Invalid Option")

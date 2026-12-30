li=[1,2,3,4,5,6,7,8]
#for finding a index number for a value or element use index()
item=int(input("Enter a element to find its index value:"))
check=item in li
if check==True:
    print("Its index number :",li.index(item))
else:
    print("Oops... It is not existing!!!")
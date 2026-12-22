print("MENU")
print("1. Pizza - Rs.150")
print("2. Burger - Rs.100")
print("3. Sandwich - Rs.80")
print("4. Coffee - Rs.50")
total=0
while True:
 choice=int(input("Select item (1-4) or 0 to finish:"))
 if choice==0:
  break
 qty=int(input("Enter quantity:"))
 if choice==1:
  price=150
  item="Pizza"
 elif choice==2:
  price=100
  item="Burger"
 elif choice==3:
  price=80
  item="Sandwich"
 elif choice==4:
  price=50
  item="Coffee"
 else:
  print("Invalid choice")
  continue
 amount=price*qty
 total+=amount
 print(item,"Amount: Rs.",amount)
print("Final Bill: Rs.",total)
print("Thank you!")
balance=0
while True:
 print("\nWALLET MENU")
 print("1. Add Money")
 print("2. Spend Money")
 print("3. Check Balance")
 print("4. Exit")
 choice=int(input("Enter your choice:"))
 if choice==1:
  amount=float(input("Enter amount to add:"))
  if amount>0:
   balance+=amount
   print("Money added successfully")
  else:
   print("Invalid amount")
 elif choice==2:
  amount=float(input("Enter amount to spend:"))
  if amount<=0:
   print("Invalid amount")
  elif amount<=balance:
   balance-=amount
   print("Money spent successfully")
  else:
   print("Insufficient balance")
 elif choice==3:
  print("Current Balance: Rs.",balance)
 elif choice==4:
  print("Thank you for using wallet")
  break
 else:
  print("Invalid choice")
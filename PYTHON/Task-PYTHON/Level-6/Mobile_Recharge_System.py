print("1. Plan 1 - Rs.199")
print("2. Plan 2 - Rs.299")
print("3. Plan 3 - Rs.399")
print("4. Plan 4 - Rs.599")
choice=int(input("Select a recharge plan:"))
if choice==1:
    amount=199
elif choice==2:
    amount=299
elif choice==3:
    amount=399
elif choice==4:
    amount=599
else:
    amount=0
    print("Invalid Selection")
if amount>0:
    print("Selected Plan Amount: Rs.",amount)
    print("Recharge Successful")
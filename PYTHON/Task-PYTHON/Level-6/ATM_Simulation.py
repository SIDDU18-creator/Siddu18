balance=10000
correct_pin=9988
print("Insert your ATM card")
pin=int(input("Enter your PIN:"))
if correct_pin==pin:
    print("select your option:")
    print("1.check balance")
    print("2.Deposite")
    print("3.withdraw")
    print("4.Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        print("Balance:",balance)
    elif choice==2:
        deposite=int(input("Insert your cash into ATM"))
        balance+=deposite
        print(deposite,"deposited successfully")
    elif choice==3:
        amount=int(input("Enter amount:"))
        if amount>balance:
            print("Insufficient Balance")
        elif amount<=0:
            print("Invalid withdrawal amount")
        else:
            balance-=amount
            print("Remaining Balance:",balance)
    elif choice==3:
        print("Thank you for visiting Us!!...Take your ATM card")
    else:
        print("Invalid option")
else:
    print("Incorrect PIN")
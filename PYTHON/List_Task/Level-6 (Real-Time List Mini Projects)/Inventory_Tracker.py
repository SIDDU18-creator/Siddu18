products=[]
stocks=[]
n=int(input("Enter number of products:"))
for i in range(n):
    name=input("Enter product name:")
    stock=int(input("Enter stock quantity:"))
    products.append(name)
    stocks.append(stock)
while True:
    print("\n1.View Stock")
    print("2.Purchase")
    print("3.Sale")
    print("4.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        for i in range(len(products)):
            print(products[i],":",stocks[i])
    elif choice==2:
        name=input("Enter product name:")
        if name in products:
            quantity=int(input("Enter purchase quantity:"))
            stocks[products.index(name)]+=quantity
            print("Stock Updated")
        else:
            print("Product Not Found")
    elif choice==3:
        name=input("Enter product name:")
        if name in products:
            quantity=int(input("Enter sale quantity:"))
            index=products.index(name)
            if quantity<=stocks[index]:
                stocks[index]-=quantity
                print("Sale Successful")
            else:
                print("Insufficient Stock")
        else:
            print("Product Not Found")
    elif choice==4:
        break
    else:
        print("Invalid Choice")
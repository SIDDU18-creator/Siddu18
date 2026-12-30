products=[]
quantities=[]
prices=[]
n=int(input("Enter number of products:"))
for i in range(n):
    name=input("Enter product name:")
    quantity=int(input("Enter quantity:"))
    price=float(input("Enter price:"))
    products.append(name)
    quantities.append(quantity)
    prices.append(price)
subtotal=0
for i in range(len(products)):
    total=quantities[i]*prices[i]
    subtotal+=total
    print(products[i],":",total)
print("Subtotal:",subtotal)
if subtotal>=1000:
    discount=subtotal*10/100
else:
    discount=0
print("Discount:",discount)
print("Final Bill:",subtotal-discount)
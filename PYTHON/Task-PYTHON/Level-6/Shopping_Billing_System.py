n=int(input("Enter number of products:"))
subtotal=0
for i in range(n):
    price=float(input("Enter product price:"))
    quantity=int(input("Enter quantity:"))
    subtotal+=price*quantity
discount=subtotal*0.10
final_bill=subtotal-discount
print("Subtotal:",subtotal)
print("Discount:",discount)
print("Final Bill:",final_bill)
amount=float(input("Enter total order amount: "))
if amount<0:
    print("Invalid order amount")
elif amount>=5000:
    discount=amount*0.20
    print("Discount: 20%")
elif amount>=3000:
    discount=amount*0.15
    print("Discount: 15%")
elif amount>=1000:
    discount=amount*0.10
    print("Discount: 10%")
else:
    discount=0
    print("No discount")
if amount>=0:
    final_amount=amount-discount
    print("Order Amount: ₹",amount)
    print("Discount Amount: ₹",discount)
    print("Final Bill: ₹",final_amount)
income=float(input("Enter your annual income: "))
if income<0:
    print("Invalid income")
elif income<=300000:
    tax=0
elif income<=700000:
    tax=(income-300000)*0.05
elif income<=1000000:
    tax=20000+(income-700000)*0.10
elif income<=1200000:
    tax=50000+(income-1000000)*0.15
elif income<=1500000:
    tax=80000+(income-1200000)*0.20
else:
    tax=140000+(income-1500000)*0.30
if income>=0:
    print("Annual Income: /-", income)
    print("Income Tax: /-", tax)
    print("Remaining Income: /-", income - tax)
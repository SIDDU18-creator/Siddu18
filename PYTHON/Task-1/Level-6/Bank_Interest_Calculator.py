p=float(input("Enter Principal Amount:"))
r=float(input("Enter Rate of Interest:"))
t=float(input("Enter Time in Years:"))
si=(p*r*t)/100
ci=p*(1+r/100)**t-p
print("Simple Interest:",si)
print("Compound Interest:",ci)
print("Simple Interest Amount:",p+si)
print("Compound Interest Amount:",p+ci)
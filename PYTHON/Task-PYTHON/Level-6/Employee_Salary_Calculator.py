basic=float(input("Enter Basic Salary:"))
hra=basic*0.20
da=basic*0.10
pf=basic*0.12
gross=basic+hra+da
deductions=pf
net=gross-deductions
print("Gross Salary:",gross)
print("Deductions:",deductions)
print("Net Salary:",net)
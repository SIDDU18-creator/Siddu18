descriptions=[]
categories=[]
amounts=[]
n=int(input("Enter number of expenses:"))
for i in range(n):
    description=input("Enter description:")
    category=input("Enter category:")
    amount=float(input("Enter amount:"))
    descriptions.append(description)
    categories.append(category)
    amounts.append(amount)
print("\nExpense Records")
for i in range(n):
    print(descriptions[i],categories[i],amounts[i])
print("Total Spending:",sum(amounts))
print("\nCategory Wise Total")
for i in range(n):
    if categories[i] not in categories[:i]:
        total=0
        for j in range(n):
            if categories[i]==categories[j]:
                total+=amounts[j]
        print(categories[i],":",total)
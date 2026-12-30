names=[]
salaries=[]
n=int(input("Enter number of employees:"))
for i in range(n):
    name=input("Enter employee name:")
    salary=float(input("Enter salary:"))
    names.append(name)
    salaries.append(salary)
total=sum(salaries)
average=total/len(salaries)
print("Total Salary:",total)
print("Average Salary:",average)
print("Highest Salary:",max(salaries))
print("Lowest Salary:",min(salaries))
print("Employees above average:")
for i in range(len(names)):
    if salaries[i]>average:
        print(names[i],salaries[i])
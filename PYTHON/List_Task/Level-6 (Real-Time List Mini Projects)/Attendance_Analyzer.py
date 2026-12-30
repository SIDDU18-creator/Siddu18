names=[]
attendance=[]
n=int(input("Enter number of students:"))
days=int(input("Enter number of days:"))
for i in range(n):
    name=input("Enter student name:")
    names.append(name)
    record=[]
    for j in range(days):
        status=input("Enter P for Present or A for Absent:")
        record.append(status.upper())
    attendance.append(record)
for i in range(n):
    present=attendance[i].count("P")
    percentage=(present/days)*100
    print(names[i],"-",percentage,"%")
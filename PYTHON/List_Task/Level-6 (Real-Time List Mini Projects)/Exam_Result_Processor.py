names=[]
marks=[]
n=int(input("Enter number of students:"))
subjects=int(input("Enter number of subjects:"))
for i in range(n):
    name=input("Enter student name:")
    names.append(name)
    record=[]
    for j in range(subjects):
        mark=int(input("Enter subject marks:"))
        record.append(mark)
    marks.append(record)
totals=[]
for i in range(n):
    total=sum(marks[i])
    average=total/subjects
    totals.append(total)
    if average>=90:
        grade="A"
    elif average>=75:
        grade="B"
    elif average>=50:
        grade="C"
    else:
        grade="Fail"
    print("\nName:",names[i])
    print("Total:",total)
    print("Average:",average)
    print("Grade:",grade)
print("\nClass Ranking")
for i in range(n):
    rank=1
    for j in range(n):
        if totals[j]>totals[i]:
            rank+=1
    print(names[i],"Rank:",rank)
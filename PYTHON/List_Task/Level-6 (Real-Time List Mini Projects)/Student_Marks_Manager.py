names=[]
marks=[]
n=int(input("Enter number of students:"))
for i in range(n):
    name=input("Enter student name:")
    mark=int(input("Enter student marks:"))
    names.append(name)
    marks.append(mark)
print("\nStudent Records")
for i in range(len(names)):
    print("Name:",names[i],"Marks:",marks[i])
average=sum(marks)/len(marks)
print("Class Average:",average)
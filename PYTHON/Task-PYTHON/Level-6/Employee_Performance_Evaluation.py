name=input("Enter employee name:")
attendance=float(input("Enter attendance percentage:"))
task=float(input("Enter task completion percentage:"))
score=float(input("Enter performance score:"))
print("\nEMPLOYEE PERFORMANCE REPORT")
print("Employee Name:",name)
print("Attendance:",attendance,"%")
print("Task Completion:",task,"%")
print("Performance Score:",score)
if attendance<0 or attendance>100 or task<0 or task>100 or score<0 or score>100:
 print("Invalid percentage or score")
elif score>=90:
 print("Performance: Excellent")
elif score>=75:
 print("Performance: Good")
elif score>=50:
 print("Performance: Average")
else:
 print("Performance: Poor")
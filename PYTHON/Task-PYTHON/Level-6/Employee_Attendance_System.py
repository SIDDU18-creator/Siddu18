total=int(input("Enter Total Working Days:"))
present=int(input("Enter Present Days:"))
absent=total-present
percentage=(present/total)*100
print("Present Days:",present)
print("Absent Days:",absent)
print("Attendance Percentage:",percentage,"%")
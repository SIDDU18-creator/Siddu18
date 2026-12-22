marks=int(input("Enter marks:"))
if marks>89 and marks<100:
    print("Grade A")
elif marks>79 and marks<90:
    print("Grade B")
elif marks>69 and marks<80:
    print("Grade C")
elif marks>34 and marks<70:
    print("Grade D")
else:
    print("Fail")
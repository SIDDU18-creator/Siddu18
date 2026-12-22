age=int(input("Enter your age: "))
if age<0:
    print("Invalid age")
elif age<=5:
    print("Ticket Price: Free")
elif age<=12:
    print("Ticket Price: ₹50")
elif age<=17:
    print("Ticket Price: ₹100")
elif age<=59:
    print("Ticket Price: ₹150")
else:
    print("Ticket Price: ₹100")
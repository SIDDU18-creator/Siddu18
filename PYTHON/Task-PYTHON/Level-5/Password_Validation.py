password=input("Enter your password:")
upper=False
lower=False
digit=False
special=False
for ch in password:
    if ch.isupper():
        upper=True
    elif ch.islower():
        lower=True
    elif ch.isdigit():
        digit=True
    else:
        special=True
if len(password)>=8 and upper and lower and digit and special:
    print("Valid Password")
else:
    print("Invalid Password")
    if len(password)<8:
        print("Minimum 8 characters required")
    if not upper:
        print("At least one uppercase letter required")
    if not lower:
        print("At least one lowercase letter required")
    if not digit:
        print("At least one digit required")
    if not special:
        print("At least one special character required")
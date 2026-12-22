char=input("Enter a character:")
if len(char)!=1:
    print("Please Enter only one character")
elif char.isupper():
    print("Upper case character")
elif char.islower():
    print("Lower case character")
elif char.isdigit():
    print("Digit")
else:
    print("Special character")

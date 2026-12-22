username=input("Enter your username:")
password=input("Enter your password:")
correct_user="sasi18"
correct_pass="sasi@18"
if correct_user==username and correct_pass==password:
    print("Login Successfully!")
elif correct_user==username or correct_pass==password:
    print("Invalid username or password")
else:
    print("Enter the valid username and password")
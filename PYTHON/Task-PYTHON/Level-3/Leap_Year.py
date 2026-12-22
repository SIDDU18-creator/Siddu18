year=int(input("Enter Year:"))
if year%4==0 and year%400==0:
    print(year,"leap year")
else:
    print(year,"is not leap year")
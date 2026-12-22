sub1=int(input("Enter subject 1:"))
sub2=int(input("Enter subject 2:"))
sub3=int(input("Enter subject 3:"))
sub4=int(input("Enter subject 4:"))
sub5=int(input("Enter subject 5:"))
total=sub1+sub2+sub3+sub4+sub5
avg=total/5
print("Studets Details:")
if min(sub1,sub2,sub3,sub4,sub5)>34 and max(sub1,sub2,sub3,sub4,sub5)<=100:
    if avg>90:
        print("Total:",total)
        print("Average:",avg)
        print("Grade:A")
        print("Result:Pass")
    elif avg>75:
        print("Total:",total)
        print("Average:",avg)
        print("Grade:B")
        print("Result:Pass")
    elif avg>55:
        print("Total:",total)
        print("Average:",avg)
        print("Grade:C")
        print("Result:Pass")
    else:
        print("Total:",total)
        print("Average:",avg)
        print("Grade:D")
        print("Result:Pass")
else:
    print("Total:",total)
    print("Average:",avg)
    print("Result:false")
names=[]
numbers=[]
while True:
    print("\n1.Add Contact")
    print("2.View Contacts")
    print("3.Search Contact")
    print("4.Update Contact")
    print("5.Delete Contact")
    print("6.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        name=input("Enter name:")
        number=input("Enter phone number:")
        names.append(name)
        numbers.append(number)
        print("Contact Added")
    elif choice==2:
        for i in range(len(names)):
            print(names[i],":",numbers[i])
    elif choice==3:
        name=input("Enter name to search:")
        if name in names:
            i=names.index(name)
            print(names[i],":",numbers[i])
        else:
            print("Contact Not Found")
    elif choice==4:
        name=input("Enter name to update:")
        if name in names:
            i=names.index(name)
            numbers[i]=input("Enter new number:")
            print("Contact Updated")
        else:
            print("Contact Not Found")
    elif choice==5:
        name=input("Enter name to delete:")
        if name in names:
            i=names.index(name)
            names.pop(i)
            numbers.pop(i)
            print("Contact Deleted")
        else:
            print("Contact Not Found")
    elif choice==6:
        break
    else:
        print("Invalid Choice")
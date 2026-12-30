titles=[]
authors=[]
availability=[]
while True:
    print("\n1.Add Book")
    print("2.View Books")
    print("3.Search Book")
    print("4.Issue Book")
    print("5.Return Book")
    print("6.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        title=input("Enter book title:")
        author=input("Enter author name:")
        titles.append(title)
        authors.append(author)
        availability.append("Available")
        print("Book Added")
    elif choice==2:
        for i in range(len(titles)):
            print(titles[i],"-",authors[i],"-",availability[i])
    elif choice==3:
        title=input("Enter book title:")
        if title in titles:
            i=titles.index(title)
            print(titles[i],"-",authors[i],"-",availability[i])
        else:
            print("Book Not Found")
    elif choice==4:
        title=input("Enter book title:")
        if title in titles:
            i=titles.index(title)
            if availability[i]=="Available":
                availability[i]="Issued"
                print("Book Issued")
            else:
                print("Book Already Issued")
        else:
            print("Book Not Found")
    elif choice==5:
        title=input("Enter book title:")
        if title in titles:
            i=titles.index(title)
            if availability[i]=="Issued":
                availability[i]="Available"
                print("Book Returned")
            else:
                print("Book Already Available")
        else:
            print("Book Not Found")
    elif choice==6:
        break
    else:
        print("Invalid Choice")
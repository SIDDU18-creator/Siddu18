tasks=[]
while True:
    print("\n1.Add Task")
    print("2.View Tasks")
    print("3.Complete Task")
    print("4.Delete Task")
    print("5.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        task=input("Enter task:")
        tasks.append([task,"Pending"])
        print("Task Added")
    elif choice==2:
        for i in range(len(tasks)):
            print(i+1,tasks[i][0],"-",tasks[i][1])
    elif choice==3:
        n=int(input("Enter task number:"))
        if 1<=n<=len(tasks):
            tasks[n-1][1]="Completed"
            print("Task Completed")
        else:
            print("Invalid task number")
    elif choice==4:
        n=int(input("Enter task number:"))
        if 1<=n<=len(tasks):
            tasks.pop(n-1)
            print("Task Deleted")
        else:
            print("Invalid task number")
    elif choice==5:
        break
    else:
        print("Invalid Choice")
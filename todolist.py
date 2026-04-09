task = []
while True:
    print("---To-Do-List")
    print("1.add the list")
    print("2.Remove the list")
    print("3.show the list")
    print("4. Exit")
    choice = int(input("Enter your choice"))
    if choice == 1:
        tasks = input("Add the task in the list:")
        task.append(tasks)
    elif choice == 2:
        tasks = input("Remove the task in the list:")
        if tasks in task:
            task.remove(tasks)
        else:
            print("The list was not found")
    elif choice == 3:
        print("your task list", task)
    elif choice == 4:
        break
    else:
        print("Invalid choice")

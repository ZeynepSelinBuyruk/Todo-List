toDoList = []
def addTask(toDoList):
    task = input("Enter a task: ").strip()
    if not task:
        print("A task cannot be empty.")
        return
    toDoList.append(task)
    print("Task added to the list.")

def viewTasks(toDoList):
    print("To-Do List:")
    for i in toDoList:
        print("- " + i)

def removeTask(toDoList):
    task = input("Enter the task to remove: ")
    if task in toDoList:
        toDoList.remove(task)
        print("Task removed from the list.")
    else:
        print("Task not found in the list.")

def main():
    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")
        
        if choice == '1':
            addTask(toDoList)
        elif choice == '2':
            viewTasks(toDoList)
        elif choice == '3':
            removeTask(toDoList)
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

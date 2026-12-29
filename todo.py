toDoList = []
def addTask(toDoList):
    task = input("Enter a task: ").strip()
    if not task:
        print("A task cannot be empty.")
        return
    toDoList.append(task)
    print("Task added to the list.")

def viewTasks(toDoList):
    if not toDoList:
        print("The list is empty.")
        return
    print("To-Do List:")
    for number, task in enumerate(toDoList, start=1):
        print(f"{number}. {task}")

def chooseTask(toDoList, message):
    viewTasks(toDoList)
    if not toDoList:
        return None
    number = input(message).strip()
    if number.isdecimal() and 1 <= int(number) <= len(toDoList):
        return int(number) - 1
    print("There is no task with this number.")
    return None

def removeTask(toDoList):
    index = chooseTask(toDoList, "Number of the task to remove: ")
    if index is not None:
        toDoList.pop(index)
        print("Task removed from the list.")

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

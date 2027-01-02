import json
import os
from datetime import date

FILE_NAME = "tasks.json"
PRIORITIES = {"1": "high", "2": "normal", "3": "low"}

def loadTasks(fileName):
    try:
        with open(fileName, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        # Keep the damaged file, because the next save would overwrite it
        os.replace(fileName, fileName + ".damaged")
        print(f"The saved tasks could not be read. The file was kept as {fileName}.damaged.")
        return []

def saveTasks(toDoList, fileName):
    with open(fileName, "w", encoding="utf-8") as file:
        json.dump(toDoList, file, ensure_ascii=False, indent=2)

def readDate(message):
    while True:
        text = input(message).strip()
        if not text:
            return None
        try:
            return date.fromisoformat(text).isoformat()
        except ValueError:
            print("Write the date like 2026-03-15.")

def sortTasks(toDoList):
    # Unfinished tasks first, then by priority, then the closest due date
    order = list(PRIORITIES.values())
    toDoList.sort(key=lambda task: (task["done"], order.index(task["priority"]), task.get("due") or "9999"))

def addTask(toDoList):
    task = input("Enter a task: ").strip()
    if not task:
        print("A task cannot be empty.")
        return
    choice = input("Priority (1: high, 2: normal, 3: low, Enter: normal): ").strip()
    priority = PRIORITIES.get(choice, "normal")
    due = readDate("Due date (YYYY-MM-DD, Enter: none): ")
    toDoList.append({"title": task, "done": False, "priority": priority, "due": due})
    sortTasks(toDoList)
    print("Task added to the list.")

def dueText(task):
    due = task.get("due")  # tasks saved by older versions have no due date
    if not due:
        return ""
    late = not task["done"] and due < date.today().isoformat()
    return f" - due {due}" + (" LATE" if late else "")

def viewTasks(toDoList):
    if not toDoList:
        print("The list is empty.")
        return
    print("To-Do List:")
    for number, task in enumerate(toDoList, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']} ({task['priority']}){dueText(task)}")

def chooseTask(toDoList, message):
    viewTasks(toDoList)
    if not toDoList:
        return None
    number = input(message).strip()
    if number.isdecimal() and 1 <= int(number) <= len(toDoList):
        return int(number) - 1
    print("There is no task with this number.")
    return None

def editTask(toDoList):
    index = chooseTask(toDoList, "Number of the task to edit: ")
    if index is not None:
        title = input("New text: ").strip()
        if not title:
            print("A task cannot be empty.")
            return
        toDoList[index]["title"] = title
        print("Task updated.")

def completeTask(toDoList):
    index = chooseTask(toDoList, "Number of the task to mark as done or not done: ")
    if index is not None:
        task = toDoList[index]
        task["done"] = not task["done"]
        sortTasks(toDoList)
        print("Task marked as done." if task["done"] else "Task marked as not done.")

def removeTask(toDoList):
    index = chooseTask(toDoList, "Number of the task to remove: ")
    if index is not None:
        toDoList.pop(index)
        print("Task removed from the list.")

def removeFinished(toDoList):
    count = sum(task["done"] for task in toDoList)
    if count == 0:
        print("There are no finished tasks.")
        return
    if input(f"Remove {count} finished task(s)? (yes/no): ").strip().lower() == "yes":
        toDoList[:] = [task for task in toDoList if not task["done"]]
        print("Finished tasks removed.")

def main():
    toDoList = loadTasks(FILE_NAME)
    while True:
        print("\nTo-Do List Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done / Not Done")
        print("4. Edit Task")
        print("5. Remove Task")
        print("6. Remove Finished Tasks")
        print("7. Exit")
        choice = input("Choose an option (1-7): ")

        if choice == '1':
            addTask(toDoList)
        elif choice == '2':
            viewTasks(toDoList)
        elif choice == '3':
            completeTask(toDoList)
        elif choice == '4':
            editTask(toDoList)
        elif choice == '5':
            removeTask(toDoList)
        elif choice == '6':
            removeFinished(toDoList)
        elif choice == '7':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
        saveTasks(toDoList, FILE_NAME)

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):  # Ctrl+C or Ctrl+D
        print("\nExiting the program.")

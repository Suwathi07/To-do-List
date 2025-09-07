# Empty task list to begin with
task_list = []

def add_task():
    task = input("Enter the new task: ")
    task_list.append({"task": task, "done": False})
    print("Task added.\n")

def view_tasks():
    if not task_list:
        print("No tasks in the list.\n")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(task_list, start=1):
            status = "Done" if task["done"] else "Pending"
            print(f"{i}. {task['task']} - {status}")
        print()

def mark_task_done():
    if not task_list:
        print("No tasks to mark.\n")
        return
    view_tasks()
    try:
        number = int(input("Enter the task number to mark as done: "))
        if 1 <= number <= len(task_list):
            confirm = input("Type 'completed' to confirm: ").strip().lower()
            if confirm == "completed":
                task_list[number - 1]["done"] = True
                print(f"Task '{task_list[number - 1]['task']}' marked as done.\n")
            else:
                print("Confirmation failed. Task not marked.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete_task():
    if not task_list:
        print("No tasks to delete.\n")
        return
    view_tasks()
    try:
        number = int(input("Enter the task number to delete: "))
        if 1 <= number <= len(task_list):
            confirm = input(f"Are you sure you want to delete task '{task_list[number - 1]['task']}'? Type 'yes' to confirm: ").strip().lower()
            if confirm == "yes":
                deleted_task = task_list.pop(number - 1)
                print(f"Task '{deleted_task['task']}' deleted.\n")
            else:
                print("Deletion cancelled.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main menu loop
while True:
    print("To-Do List Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_task_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1 to 5.\n")

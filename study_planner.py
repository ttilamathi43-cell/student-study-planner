
tasks = []

def add_task():
    task = input("Enter your study task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Study Tasks:")
        for i, task in enumerate(tasks, 1):
            print(i, ".", task)

def edit_task():
    if not tasks:
        print("No tasks available to edit.")
    else:
        view_tasks()
        try:
            choice = int(input("\nEnter task number to edit: "))

            if 1 <= choice <= len(tasks):
                new_task = input("Enter the updated task: ")
                tasks[choice - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")

def main():
    while True:
        print("\n===== STUDENT STUDY PLANNER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Edit Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            edit_task()
        elif choice == "4":
            print("Happy Learning!")
            break
        else:
            print("Invalid choice!")

main()

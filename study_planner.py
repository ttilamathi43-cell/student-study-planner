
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

def main():
    while True:
        print("\n===== STUDENT STUDY PLANNER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Happy Learning!")
            break
        else:
            print("Invalid choice!")

main()

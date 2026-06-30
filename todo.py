tasks = []

def load_tasks_from_file():
    """Load tasks from tasks.txt file"""
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                task = line.strip()
                if task:
                    tasks.append(task)
    except FileNotFoundError:
        pass


def save_tasks_to_file():
    """Save tasks to tasks.txt file"""
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


def display_menu():
    """Display the main menu"""
    print("\n===== TO-DO LIST =====\n")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit\n")
    choice = input("Enter your choice: ")
    return choice.strip().lower()


def view_tasks():
    """Display all tasks"""
    print("\nYour Tasks\n")
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    print()


def add_task():
    """Add a new task"""
    task = input("\nEnter task: ")
    tasks.append(task)
    print("Task Added Successfully!\n")
    save_tasks_to_file()


def remove_task():
    """Remove a task by number"""
    if len(tasks) == 0:
        print("\nNo tasks available.")
        return
    
    print("\nYour Tasks\n")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    
    try:
        task_number = int(input("\nEnter task number to remove: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print("Task Removed Successfully!\n")
            save_tasks_to_file()
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    """Main function to run the application"""
    load_tasks_from_file()
    
    while True:
        choice = display_menu()
        
        if choice in ("1", "view", "view tasks", "tasks", "show", "show tasks"):
            view_tasks()
        elif choice in ("2", "add", "add task", "new", "new task"):
            add_task()
        elif choice in ("3", "remove", "remove task", "delete", "delete task"):
            remove_task()
        elif choice in ("4", "exit", "quit"):
            print("Thank you for using To-Do App!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()

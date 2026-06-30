# Console To-Do List Application

## Features
- Add tasks
- View tasks
- Remove tasks
- Stores tasks permanently using a text file

## Technologies
- Python
- File Handling
- Lists

## How to Run

1. Navigate to the Task-2-Todo-App directory
2. Run the application using:
   ```
   python todo.py
   ```

## Menu Options

1. **View Tasks** - Display all current tasks with numbering
2. **Add Task** - Add a new task to the list
3. **Remove Task** - Remove a task by its number
4. **Exit** - Exit the application

## Data Persistence

All tasks are automatically saved to `tasks.txt` whenever you add or remove a task. This ensures that your tasks are preserved even after closing the application.

## Example Usage

```
===== TO-DO LIST =====

1. View Tasks
2. Add Task
3. Remove Task
4. Exit

Enter your choice: 2

Enter task: Buy Milk
Task Added Successfully!

===== TO-DO LIST =====

1. View Tasks
2. Add Task
3. Remove Task
4. Exit

Enter your choice: 1

Your Tasks

1. Buy Milk
```

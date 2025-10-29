# Recursive To-Do List Manager

tasks = []  # List to store tasks

def todo_manager():
    print("\n=== Recursive To-Do List Manager ===")
    print("Options: add | remove | display | exit")

    choice = input("Enter your choice: ").lower()

    # Add a new task
    if choice == "add":
        task = input("Enter a task to add: ").strip()
        if not task:
            print("Task cannot be empty!")
        else:
            tasks.append(task)
            print(f"'{task}' added successfully!")
        return todo_manager()  # Recursive call

    # Remove a task
    elif choice == "remove":
        if not tasks:
            print("No tasks to remove!")
        else:
            print("\nYour To-Do List:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
            try:
                num = int(input("Enter task number to remove: "))
                if 1 <= num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    print(f"'{removed}' has been removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        return todo_manager()  # Recursive call

    # Display all tasks
    elif choice == "display":
        if not tasks:
            print("Your To-Do List is empty.")
        else:
            print("\n--- Your To-Do List ---")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
        return todo_manager()  # Recursive call

    # Exit the program
    elif choice == "exit":
        print("Exiting Recursive To-Do List Manager...")
        return  # Base case – end recursion

    # Invalid input
    else:
        print("Invalid option! Try again.")
        return todo_manager()  # Recursive call


# Start the recursive program
todo_manager()

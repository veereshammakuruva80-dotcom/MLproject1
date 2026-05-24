import os

TASK_FILE = "tasks.txt"

# Load tasks from file

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []

    with open(TASK_FILE, "r") as file:
        tasks = file.readlines()

    return [task.strip() for task in tasks]

# Save tasks to file

def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Display tasks

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\nYour Tasks:")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

# Add task

def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")
    # Remove task

def remove_task(tasks):
    show_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("Enter task number to remove: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"Removed task: {removed}")
        else:
            print("Invalid task number")

    except ValueError:
        print("Please enter a valid number")
# Simple recommendation

def recommend_task(tasks):
    if not tasks:
        print("\nNo tasks available for recommendation.")
        return

    important_keywords = ["project", "exam", "assignment", "meeting"]

    recommended = []

    for task in tasks:
        for keyword in important_keywords:
            if keyword.lower() in task.lower():
                recommended.append(task)
                break

    if recommended:
        print("\nRecommended Priority Tasks:")
        for task in recommended:
            print("-", task)
    else:
        print("\nNo priority tasks found.")
# Main program

def main():
    tasks = load_tasks()

    while True:
        print("\n===== SIMPLE TASK LIST =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Recommend Tasks")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            recommend_task(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

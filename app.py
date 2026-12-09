from task_manager import TaskManager


def main():
    manager = TaskManager()

    while True:
        print("\nTaskFlow")
        print("1. Add task")
        print("2. List all tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            try:
                task = manager.add_task(title)
                print(f"Added task #{task['id']}: {task['title']}")
            except ValueError as error:
                print(error)
        elif choice == "2":
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            for task in tasks:
                status = "Done" if task["completed"] else "Open"
                print(f"{task['id']}. {task['title']} [{status}]")
        elif choice == "3":
            try:
                task_id = int(input("Task ID to complete: "))
                manager.complete_task(task_id)
                print("Task completed.")
            except (ValueError, KeyError) as error:
                print(f"Unable to complete task: {error}")
        elif choice == "4":
            try:
                task_id = int(input("Task ID to delete: "))
                manager.delete_task(task_id)
                print("Task deleted.")
            except (ValueError, KeyError) as error:
                print(f"Unable to delete task: {error}")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Choose 1-5.")


if __name__ == "__main__":
    main()

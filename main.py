from storage import load_tasks, save_tasks
from tasks import add_task, list_tasks, mark_task, update_task, delete_task, search_tasks, renumber_tasks, search_by_id, filter_tasks

def main():
    tasks = load_tasks()
    renumber_tasks(tasks)
    while True:
        print("\n==== TODO APP ====")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task complete")
        print("4. Update task")
        print("5. Delete task")
        print("6. Search tasks")
        print("7. Filter tasks")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            title = input("Enter task title: ").strip()
            desc = input("Enter description (optional): ").strip()
            priority_input = input("Enter priority (1-High, 2-Low, 3-Medium, optional): ").strip()
            priority = None
            if priority_input:
                try:
                    pri_num = int(priority_input)
                    if pri_num == 1:
                        priority = "High"
                    elif pri_num == 2:
                        priority = "Low"
                    elif pri_num == 3:
                        priority = "Medium"
                    else:
                        print("Invalid priority, setting to Medium.")
                        priority = "Medium"
                except ValueError:
                    print("Invalid input, setting to Medium.")
                    priority = "Medium"
            due_date = input("Enter due date (optional, e.g., tomorrow): ").strip()
            add_task(tasks, title, desc, priority, due_date)
        elif choice == '2':
            list_tasks(tasks)
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to mark complete/incomplete: ").strip())
                mark_task(tasks, task_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to update: ").strip())
                update_task(tasks, task_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '5':
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                delete_task(tasks, task_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '6':
            search_type = input("Search by (1) Keyword or (2) ID: ").strip()
            if search_type == '1':
                keyword = input("Enter keyword to search in title/description: ").strip()
                search_tasks(tasks, keyword)
            elif search_type == '2':
                try:
                    task_id = int(input("Enter task ID to search: ").strip())
                    search_by_id(tasks, task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            else:
                print("Invalid option.")
        elif choice == '7':
            status = input("Enter status to filter (completed/pending): ").strip().lower()
            filter_tasks(tasks, status)
        elif choice == '0':
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()
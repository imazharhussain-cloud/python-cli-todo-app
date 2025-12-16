from storage import save_tasks
from colorama import Fore, Style, init
import datetime

init(autoreset=True)

def add_task(tasks, title, desc=None, priority=None, due_date=None):
    if not title.strip():
        print("Task title cannot be empty.")
        return
    task_id = max([t.get('id', 0) for t in tasks], default=0) + 1
    task = {'id': task_id, 'title': title, 'done': False}
    if desc and desc.strip():
        task['desc'] = desc.strip()
    if priority:
        task['priority'] = priority
    if due_date and due_date.strip():
        task['due_date'] = due_date.strip()
    else:
        # Auto-fill with current local date in MM/DD/YYYY format
        task['due_date'] = datetime.datetime.now().strftime("%m/%d/%Y")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")

def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    # Print header
    print(f"{'ID':<3} {'Title':<20} {'Status':<10} {'Description':<20} {'Priority':<10} {'Due Date':<15}")
    print("-" * 80)
    for task in tasks:
        status = Fore.GREEN + "Done" if task['done'] else Fore.RED + "Not Done"
        desc = task.get('desc', '')
        pri = task.get('priority', '')
        due = task.get('due_date', '')
        line = f"{task['id']:<3} {task['title']:<20} {status:<10} {desc:<20} {pri:<10} {due:<15}"
        print(line)

def mark_task(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = not task['done']
            save_tasks(tasks)
            print(f"Task {task_id} marked as {'Done' if task['done'] else 'Not Done'}.")
            return
    print("Task not found.")

def update_task(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            print(f"Current title: {task['title']}")
            new_title = input("Enter new title (leave blank to keep same): ").strip()
            if new_title:
                task['title'] = new_title
            new_desc = input("Enter new description (leave blank to keep same): ").strip()
            if new_desc:
                task['desc'] = new_desc
            elif 'desc' in task and not new_desc:
                pass  # keep same
            new_priority_input = input("Enter new priority (1-High, 2-Low, 3-Medium, leave blank to keep same): ").strip()
            if new_priority_input:
                try:
                    pri_num = int(new_priority_input)
                    if pri_num == 1:
                        task['priority'] = "High"
                    elif pri_num == 2:
                        task['priority'] = "Low"
                    elif pri_num == 3:
                        task['priority'] = "Medium"
                    else:
                        print("Invalid priority, keeping same.")
                except ValueError:
                    print("Invalid input, keeping same.")
            new_due_date = input("Enter new due date (leave blank to keep same): ").strip()
            if new_due_date:
                task['due_date'] = new_due_date
            elif 'due_date' in task and not new_due_date:
                pass
            save_tasks(tasks)
            print("Task updated successfully.")
            return
    print("Task not found.")

def delete_task(tasks, task_id):
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            tasks.pop(i)
            renumber_tasks(tasks)
            save_tasks(tasks)
            print("Task deleted successfully.")
            return
    print("Task not found.")

def renumber_tasks(tasks):
    for i, task in enumerate(tasks, start=1):
        task['id'] = i

def search_tasks(tasks, keyword):
    if not keyword.strip():
        print("Keyword cannot be empty.")
        return
    matches = [task for task in tasks if keyword.lower() in task['title'].lower() or ('desc' in task and keyword.lower() in task['desc'].lower())]
    if not matches:
        print("No tasks found matching the keyword.")
        return
    print(f"Tasks matching '{keyword}':")
    list_tasks(matches)

def search_by_id(tasks, task_id):
    for task in tasks:
        if task['id'] == task_id:
            print("Task found:")
            list_tasks([task])  # Display as a single-item list
            return
    print("Task not found.")

def filter_tasks(tasks, status):
    if status == 'completed':
        filtered = [task for task in tasks if task['done']]
    elif status == 'pending':
        filtered = [task for task in tasks if not task['done']]
    else:
        print("Invalid status.")
        return
    if not filtered:
        print(f"No {status} tasks found.")
        return
    print(f"{status.capitalize()} tasks:")
    list_tasks(filtered)
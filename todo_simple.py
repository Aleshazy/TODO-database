tasks = [
    {'id': 1, 'description': 'Play', 'is_complete': False},
    {'id': 2, 'description': 'Go to the gym', 'is_complete': True},
    {'id': 3, 'description': 'Sleep', 'is_complete': False}
]

def count_uncompleted_tasks():
    count = 0
    for task in tasks:
        if not task['is_complete']:
            count += 1
    return count

def toggle_task_complete(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['is_complete'] = not task['is_complete']
            print(f"Task {task_id} is now {'done' if task['is_complete'] else 'not done'}")
            return
    print(f"Task with id {task_id} not found")

def delete_task(task_id):
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            if not task['is_complete']:
                print("Cannot delete unfinished task")
                return
            del tasks[i]
            print(f"Task {task_id} deleted")
            return
    print(f"Task with id {task_id} not found")

def print_tasks():
    print("List of tasks:")
    for task in tasks:
        status = "Done" if task['is_complete'] else "Not done"
        print(f"{task['id']}: {task['description']} - {status}")

def add_task(description):
    next_id = max([t['id'] for t in tasks], default=0) + 1
    tasks.append({'id': next_id, 'description': description, 'is_complete': False})
    print(f"Task {next_id} added")


def show_tasks_mode():
    while True:
        print("\nList of tasks:")
        for task in tasks:
            status = "Done" if task['is_complete'] else "Not done"
            print(f"{task['id']}: {task['description']} - {status}")
        print("\n0 - Back to menu")
        c = input("Enter 0 to go back: ").strip()
        if c == '0':
            break
        else:
            print("Try again, press 0 to go back")

while True:
    print("\nMenu:")
    print("1 - Show tasks")
    print("2 - Count unfinished tasks")
    print("3 - Toggle task complete")
    print("4 - Delete task (only if complete)")
    print("5 - Add task")
    print("0 - Exit")
    choice = input("Enter number: ").strip()

    if choice == '1':
        show_tasks_mode()
    elif choice == '2':
        print(f"Unfinished tasks: {count_uncompleted_tasks()}")
    elif choice == '3':
        task_id = input("Task id to toggle: ").strip()
        if task_id.isdigit():
            toggle_task_complete(int(task_id))
            print_tasks()
        else:
            print("Enter valid task id")
    elif choice == '4':
        task_id = input("Task id to delete: ").strip()
        if task_id.isdigit():
            delete_task(int(task_id))
        else:
            print("Enter valid task id")
    elif choice == '5':
        desc = input("New task description: ").strip()
        if desc:
            add_task(desc)
            print_tasks()
        else:
            print("Description cannot be empty")
    elif choice == '0':
        print("Exit")
        break
    else:
        print("Wrong option, try again")
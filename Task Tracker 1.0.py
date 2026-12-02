import json; import time
try:
    with open("TaskTrackerdata.json", "r", encoding="utf-8") as file:
        task_list = json.load(file)
except FileNotFoundError: task_list = {}
def add_task():
    task_name = input("\nTask name: ")
    if task_name in task_list:
        print("This task is not available, try again (you can add numbers at the end)")
    description = input("Description of the task:")
    task_list[task_name] = description; time.sleep(1)
    return
def remove_task():
    check_list = input("Check list again?(YES/NO)")
    if check_list == "YES":
        for task in task_list.keys():
            print(task)
    selected_task_to_be_deleted = input("Select task to delete: ")
    if selected_task_to_be_deleted not in task_list:
        print("Task doesn't exist, try again.")
        return
    del task_list[selected_task_to_be_deleted]
    return
def update_task():
    selected_task_to_update = input("Select task to update: ")
    if selected_task_to_update not in task_list:
        print("Task doesn't exist!")
        return

    selected_change = input('Change "name"? "description"? or "both"?')
    match selected_change:
        case "description":
            change_description = input("Description: ")
            task_list[selected_task_to_update] = change_description
            return
        case "name":
            change_name = input("Name: ")
            if change_name in task_list:
                print("This name already exist!")
                return
            value = task_list.pop(selected_task_to_update)
            task_list[change_name] = value
            return
        case "both":
            change_description = input("Description: ")
            task_list[selected_task_to_update] = change_description
            change_name = input("Name: ")
            if change_name in task_list:
                print("This name already exist!")
                return
            value = task_list.pop(selected_task_to_update)
            task_list[change_name] = value
            return
            

def view_tasks():
    if len(task_list) == 0:
        print("It's empty!")
    for index,task in enumerate(task_list):
        print(f"{index + 1}: {task.capitalize()}")
    time.sleep(2);
    view_task_prop = input("Select task to view:")
    try:
        int(view_task_prop)
    except ValueError:
        is_not_int = True
    if is_not_int:
        if view_task_prop not in task_list:
            print("Task doesn't exist")
            return
    else:
        if int(view_task_prop) > len(task_list):
            print("Out of bound")
            return

    if is_not_int:
        print(f"{view_task_prop.capitalize()}: {task_list[view_task_prop]}")
        return
    else:
        print(f"{view_task_prop}:{task_list[view_task_prop].capitalize()}")
        return

    

print("Remember to choose Save and Exit when exiting!")
while True:
    print("\n1.View tasks\n2.Add task\n3.Update_task\n4.Delete_task\n5.Save and Exit\n")
    selected_option = input("Select a task:")
    match selected_option:
        case"2":
            add_task()
        case"1":
            view_tasks()
        case"5":
            with open("TaskTrackerdata.json", "w", encoding="utf-8") as file:
                json.dump(task_list, file)
            break
        case"4":
            remove_task()
        case"3":
            update_task()

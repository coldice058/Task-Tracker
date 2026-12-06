import json; import time; import uuid
try:
    with open("TaskTrackerdata.json", "r", encoding="utf-8") as file:
        task_list = json.load(file)
except FileNotFoundError: task_list = {}
def add_task():
    task_name = input("\nTask name: ").lower()
    description = input("Description of the task:").capitalize()
    task_list[id_generator()] = [task_name, {"Description": description, "Progression": "Not done"}] ; time.sleep(1)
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
        return
    for i, task in enumerate(task_list.values()):
        print(f"{i + 1}: {task[0].capitalize()}")
    time.sleep(1)
    viewing_task =input("Select a task: ")
    try:
        viewing_task = int(viewing_task)
        if viewing_task < 1 or viewing_task > len(task_list):
            print("This task doesn't exist")
            return
        id, task = list(task_list.items())[viewing_task - 1]
        
        print("\nName "+ task[0].capitalize());time.sleep(0.2)
        print(f"Id: {id}");time.sleep(0.2)
        for key, val in task[1].items():
            print(f"{key.capitalize()}: {val.capitalize()}")
            time.sleep(0.2)
        time.sleep(1)
        return
    except ValueError:
        viewing_task = viewing_task.lower()
        function_started = False
        for id, task in task_list.items():
            if viewing_task == task[0]:
                function_started = True
                print("\nName: " + task[0].capitalize());time.sleep(0.2)
                print(f"Id: {id}");time.sleep(0.2)
                for key, val in task[1].items():
                    print(f"{key.capitalize()}: {val.capitalize()}")
                    time.sleep(0.2)
        if not function_started:
            print("This task doesn't exist")
        time.sleep(1)
        return
def id_generator():
    id = 0
    while True:
        id += 1
        if str(id) not in task_list.keys():
            return str(id) 
print("Remember to choose Save and Exit when exiting!")
while True:
    print("\n1.View tasks\n2.Add task\n3.Update_task\n4.Delete_task\n5.Save and Exit\n")
    selected_option = input("Select a task:")
    match selected_option:
        case"1":
            view_tasks()
        case"2":
            add_task()
        case"3":
            update_task()
        case"4":
            remove_task()
        case"5":
            with open("TaskTrackerdata.json", "w", encoding="utf-8") as file:
                json.dump(task_list, file)
            break
        case _:
            print("Invalid choice")
import json
import time
try:
    with open("TaskTrackerdata.json", "r", encoding="utf-8") as file:
        task_list = json.load(file)
except FileNotFoundError: 
    task_list = {}


def get_task_id(input_for_id):
    try: 
        input_for_id = int(input_for_id)
        if input_for_id < 1 or input_for_id > len(task_list):
            print("\nThere is no task with this index")
            return None
        for i, id in enumerate(task_list.keys()):
            if i + 1 == input_for_id: 
                return [id]
    except ValueError:
        name_found = []
        for id, task in task_list.items():
            if input_for_id == task[0]:
                name_found.append(id)
        if len(name_found) == 0:
            print("Task not found")
        return name_found

def add_task():
    time.sleep(0.5)
    print("\nAvoid name with numbers only!\nCreating a new task")
    task_list[id_generator()] = [input("\nTask name: ").lower(), {"Description": input("Description: "), "Progression": "Not done"}] 
    print("Created successfully")
    time.sleep(1)

def remove_task():
    print("\nDeleting a task!\n")
    time.sleep(0.5)
    for i, task in enumerate(task_list.values()):
        print(f"{i + 1}: {task[0].capitalize()}")
        time.sleep(0.2)
    task_input = input("Select task(delete): ")
    delete_id = get_task_id(task_input)
    if delete_id == None:
        return
    if len(delete_id) > 1:
        print("\nYou're deleting every task with the same name.\nUse their index if you only want to delete one of them.")
        confirmation_deletion = input('\nWrite "CONFIRM" to continue: ')
        if confirmation_deletion != "CONFIRM":
            return

    for each_delete_id in delete_id:
        del task_list[each_delete_id]
    print("Succeed!")
    time.sleep(0.5)
    return

def update_task():
    print("\nUpdating a task\n")
    time.sleep(0.5)
    for i, task in enumerate(task_list.values()):
        print(f"{i+1}: {task[0].capitalize()}")
    selected_ids = get_task_id(input("Select task: "))
    if selected_ids == None:
        return
    if len(selected_ids) > 1:
        print("There is more than 1 task with the same name.\nPlease use their index.")
    for id in selected_ids:
        task = task_list[id]
        update_choice = input("Progress(1), name(2), or description(3): ")
        match update_choice:
            case "1":
                progress_task = input("Not done(1), In progress(2),or Done(3): ")
                match progress_task:
                    case "1":
                        progress_task = "Not done"
                    case "2":
                        progress_task = "In progress"
                    case "3":
                        progress_task = "Done"
                    case _:
                        print("Invalid choice")
                        return
                task[1]["Progression"] = progress_task
            case "2":
                task[0] = input(f"Old name: {task[0]}\nNew name: ").lower()
            case "3":
                task[1]["Description"] = input(f"\n{task[1]["Description"]}\n\nDescription: ")
            case _: 
                print("\nInvalid choice")
        return
   
def view_tasks():
    if len(task_list) == 0:
        print("It's empty!")
        time.sleep(0.5)
        return
    for i, task in enumerate(task_list.values()):
        print(f"{i + 1}: {task[0].capitalize()}")
    time.sleep(1)
    viewing_task =input("Select a task: ")
    selected_id = get_task_id(viewing_task)
    if selected_id == None:
        return
    for id in selected_id:
        time.sleep(0.2)
        print(f"\nName: {task_list[id][0].capitalize()}")
        time.sleep(0.2)
        print(f"Id: {id}")
        time.sleep(0.2)
        for key, value in list(task_list[id][1].items()):
            print(f"{key.capitalize()}: {value}")
            time.sleep(0.2)
    time.sleep(2)
    return

def id_generator():
    id = 0
    while True:
        id += 1
        if str(id) not in task_list.keys():
            return str(id) 


print("Remember to choose Save and Exit when exiting!")
time.sleep(1)


while True:
    print("\n1.View tasks\n2.Add task\n3.Update task\n4.Delete task\n5.Save and Exit\n")
    command = input("Select:")
    match command:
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
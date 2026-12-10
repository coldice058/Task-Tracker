import json
import time
import datetime

try:
    with open("TaskTrackerdata.json", "r", encoding="utf-8") as file:
        task_list = json.load(file)
except FileNotFoundError: 
    task_list = {}

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def id_generator():
    id = 0
    while True:
        id += 1
        if str(id) not in task_list.keys():
            return str(id) 

def listing_task_list():
    if len(task_list) == 0:
        print("The list is empty!")
        time.sleep(0.5)
        return 0
    for i, task in enumerate(task_list.values()):
        print(f"{i+1}: {task[0].capitalize()}")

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

    print("\nAvoid name with numbers only!\nCreating a new task")
    time.sleep(1)
    task_list[id_generator()] = [
        input("\nTask name: ").lower(),
        {
            "Description": input("Description: "),
            "Progression": "Not done",
            "Created": get_timestamp(),
            "Last updated": get_timestamp(),
        },
    ]
    time.sleep(0.5)
    print("Created successfully")
    time.sleep(0.5)

def remove_task():
    print("\nDeleting a task!\n")
    time.sleep(0.5)
    if listing_task_list() == 0:
        return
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
    if listing_task_list() == 0:
        return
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
                task[1]["Description"] = input(
                    f"\n{task[1]['Description']}\n\nDescription: "
                )
            case _: 
                print("\nInvalid choice")
                return
        task[1]["Last updated"] = get_timestamp()
        return
   
def search_task():
    if listing_task_list() == 0:
        return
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
        input("Any key to continue")
    return

def view_tasks():
    if listing_task_list() == 0:
        return
    print("\nListing all task base on progression")
    command_in_func = input("Not done(1), In progress(2), Done(3): ")
    match command_in_func:
        case "1":
            selected_progress = "Not done"
        case "2":
            selected_progress = "In progress"
        case "3":
            selected_progress = "Done"
        case _:
            print("Invalid choice")
            return
    executed = False
    for task in task_list.values():
        if task[1]["Progression"] != selected_progress:
            pass
        else:
            executed = True
            print(f"\nName: {task[0]}")
            time.sleep(0.2)
            for key, value in task[1].items():
                print(f"{key.capitalize()}: {value}")
                time.sleep(0.2)
            input("Any key to continue")
    if not executed:
        print("Empty")
    return
    

print("Remember to choose Save and Exit when exiting!")
time.sleep(1)


while True:
    print("\n1.View tasks\n2.Add task\n3.Search task\n4.Update task\n5.Delete task\n6.Save and Exit\n")
    command = input("Select:")
    match command:
        case"1":
            view_tasks()
        case"2":
            add_task()
        case"3":
            search_task()
        case"4":
            update_task()
        case"5":
            remove_task()
        case"6":
            with open("TaskTrackerdata.json", "w", encoding="utf-8") as file:
                json.dump(task_list, file)
            break
        case _:
            print("Invalid choice")
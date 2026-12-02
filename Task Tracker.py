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
print 
def remove_task(task):
    pass
def update_task(task):
    pass
def view_tasks():
    for task, value in task_list.items():
        print(f"{task.capitalize()}: {value.capitalize()}")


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
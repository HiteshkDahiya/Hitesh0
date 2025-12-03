import os

def load_task():
    tasks = []
    if os.path.exists("to_do_app.txt"):
        with open("to_do_app.txt", 'r') as file:
            tasks = [line.strip() for line in file.readlines()]

        return tasks
    else:
        print("file does not exists")


def save_task(tasks):
    with open ("to_do_app.txt","w") as file:
        for task in tasks:
            file.write(f"{task}\n")
        

def add_task(tasks):
    task = input("Enter your task description:")
    tasks.append(task)
    print(f"task '{task}' is added.")

def view_task(tasks):
    print("tasks are mentioned below:\n")
    for i, task in enumerate(tasks,start=1):
        print(f"{i}.{task}\n")

def mark_as_complete(tasks):
    task = int(input("write index no. you want to mark as completed:\n"))
    try:
        if tasks[task-1].startswith("Completed"):
            print("Task is already marked as completed")
        else:
            tasks[task-1] = "Completed " + tasks[task - 1]
            print(f"task '{task}' is marked as completed.")
    except:
        print("Given index number is out of index")
def delete_task(tasks):
    task_index =  int(input("write your task index that you want to delete:\n"))
    try:
        task = tasks.pop(task_index - 1)
        print(f"task '{task}' is deleted as commanded.")
    except:
        print("Given Task index is not available.")



def main():
    tasks = load_task()
    print("To do list app---\n")
    print("1.choose for View Tasks")      
    print("2.choose for Add Tasks")      
    print("3.choose for Mark as completed Task")      
    print("4.choose for delete Tasks")      
    print("5.choose for exit the to do app.")      

    while True:
        choice = input("choose operation(1-5)\n")

        if choice == '1':
            view_task(tasks)
        elif choice == '2':
            add_task(tasks)
            save_task(tasks)
        elif choice == '3':
            mark_as_complete(tasks)
            save_task(tasks)
        elif choice == '4':
            delete_task(tasks)
            save_task(tasks)
        elif choice == '5':
            break
        else:
            print("Choose right operation.")

main()
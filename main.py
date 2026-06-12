import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
FILE_PATH = BASE_DIR / "tasks.json"

def load_tasks():
    if not FILE_PATH.exists():
       return []
    try:
       with open(FILE_PATH,'r',encoding='utf-8') as file:
        return json.load(file)
    except json.JSONDecodeError:
        print('file tasks.json have some issue')
        return []

def save_tasks(tasks):
    with open(FILE_PATH,'w',encoding='utf-8') as file:
        json.dump(tasks,file,ensure_ascii=False, indent=4)


def show_tasks(tasks):
    if not tasks:
        print('task empty')
        return

    for task in tasks:
        status= '✅' if task['done'] else '❌'  
        print(f'{task["id"]}. {task["title"]} {status}')

def add_task(tasks):
    title = input('input task:')
    new_id = max((task["id"] for task in tasks), default=0) + 1
    new_tasks = {
          "id": new_id,
          "title": title,
          "done": False    
    }

    tasks.append(new_tasks)
    save_tasks(tasks)
    print('task append')


def complete_task(tasks):
    try:
        task_id=    int(input("input id:"))
    except ValueError:
        print("id must be integer")
        return 


    for task in tasks:
        if task["id"]== task_id:
            task['done'] = True 
            save_tasks(tasks)
            print("completed") 
            return

    print("Task in not found")


def delete_task(tasks):
    task_id= int(input('id:'))

    for task in tasks:
        if task["id"]== task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print('tasks deleted')
            return
    print('task in not found')  

def edit_task(tasks):
    try:
        task_id = int(input("input id:"))
    except ValueError:
        print("id must be integer")
        return

    for task in tasks:
        if task["id"]== task_id:
            new_title = input(
                 f'Input new title for "{task["title"]}": '
            ).strip()

            if not new_title:
                print("Title cannot be empty")
                return


            task["title"]= new_title
            save_tasks(tasks)

            print("Task updated")
            return
        
    print("Task not found")    


def main():
    tasks = load_tasks()

    while True:
        print("\n1. show task")
        print("2. add task")
        print("3. complete task")
        print("4. delete task") 
        print("5. edit task")
        print("6. exit")

        choice= input("Choose:")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            edit_task(tasks)
        elif choice == "6":    
            break
        else:
            print("invalid command") 

main()                                                   
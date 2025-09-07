#TO DO list 
print("Welcome to To-Do list app")
print('''
         1. Add Task
         2. View Tasks
         3. Mark Task as Completed
         4. Delete Task
         5. Exit''')


tasks = []


def add_task():
    Task =str(input("Enter your task : "))
    # tasks.append({"task": Task}) 
    # print(f"{Task}")
    tasks.append(Task)
    print(f"'{Task}' added.")
    return
def view_task():
    if not tasks:
        print("No task has been added yet.")
        return
    elif tasks:
        print( "Your task is here :")         
        print(tasks)
        return
    else :
        print("Something is wrong.")
def mark_done():
    view_task()
    try:
        task_num = int(input("Enter task number to mark as done: "))
        if 1 <= task_num <= len(tasks):
            n=tasks[task_num-1]
            print(f"Task '{n}' marked as done!")
            
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")
def task_dell():
    view_task()
    dell_num = int(input("Enter the number of task you want to delete :"))
    if 1 <= dell_num <= len(tasks):
        
        num =tasks[dell_num -1]
        print(f"{num}  task deleted")
        tasks.remove(num) 
        print("Here's your updated task list:")  
        print(tasks) 
        return
    else:
        print("Something is wrong")
def exit_task():
    print("Goodbye!")
while True:
    userInput = int(input(f"Choose an option : "))
    if userInput== 1 :
        add_task()
    elif userInput==2:
        view_task()
    elif userInput==3:
        mark_done()
    elif userInput==4:
        task_dell()
    elif userInput==5:
        exit_task()
        break
    else:
        print("Invalid input!")
 
   
  


#option()


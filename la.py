import os 
FILE_NAME = "tasks.txt"
def load_tasks():
    tasks = []
    if not os.path.exists(FILE_NAME):
        return tasks
    with open (r"C:\Users\MO 2024\Desktop\New folder\New Text Document.txt", "r") as file:
        for line in file :
            clean_line= line.rstrip('/n')
            tasks.append(clean_line)
    return tasks
        
def save_task(task):
    task = "python"
    with open (r"C:\Users\MO 2024\Desktop\New folder\New Text Document.txt",'a') as file:
        file.write(task + "\n")
   
def rewrite_file(tasks):
    with open (r"C:\Users\MO 2024\Desktop\New folder\New Text Document.txt",'w') as file:
        for task in tasks :
            file.write(task + "\n")

def view_tasks(tasks):

    print("\n--- Your To-Do List ---")
    if len(tasks) ==0:
        print ("your to-do list is empty!")
    else:
        for index , task in enumerate (tasks,start=1) :
            print(f"{index}.{task}")
        
def delete_task(tasks): 
    view_tasks(tasks)
    no_to_delete= input("enter the number you wanna delete")
    if not no_to_delete.sidigit():
        print ("invaild input! enter a number !!")
    else :
        index = int(no_to_delete)
        if index <1 or index >len(tasks):
            print("no task with that number.")
        else:
            real_no= index - 1
            removed= tasks.pop(real_no)
            print(f"task removed :{removed}")
            rewrite_file(tasks)
            print("Task Deleted.")
    
def main():
    current_tasks = load_tasks()
      
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Choose (1-4): ")

        if choice == '1':
            task = input("Enter task: ")
            current_tasks.append(task)
            save_task(current_tasks)
            print("task added and saved successfully!")
           
        elif choice == '2':
            view_tasks(current_tasks)

        elif choice == '3':
            delete_task(current_tasks)
            
        elif choice == '4':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
from KARO.SQLDBcreation import *

SERVER = r"DESKTOP-C5R8VD0\SQLSERVER_TS"   # adjust to your server/instance

def add_task():
    t_title = input('Enter task title: ')
    t_des = input('Enter task description: ')
    return t_title, t_des    

def insert_task(task_T, task_D):
    conn = get_connection(database='taskDB')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Tasks (Task_title, Task_Description) VALUES (?, ?)",
        (task_T, task_D)
    )
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Inserted {task_T}.")

def display_task():
    conn = get_connection(database='taskDB')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Tasks")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def complete_task():
    TaskId = int(input('Enter the task ID you want to mark as complete: '))
    NewStatus = 1
    return TaskId, NewStatus

def update_task_status(task_id, task_Stat=1):
    conn = get_connection(database='taskDB')
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE Tasks SET Task_status=? WHERE Task_ID=?',
        (task_Stat, task_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Task {task_id} updated to status '{task_Stat}'.")
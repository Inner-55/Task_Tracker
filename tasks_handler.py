
import datetime as dt
import json
import os


# JSON file path
FILE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Tasks.json"
)


# Load tasks
def LOAD_TASKS():

    try:
        with open(FILE_PATH, "r") as file:

            content = file.read()

            if not content.strip():
                SAVE_TASKS([])
                return []

            tasks = json.loads(content)

            if not isinstance(tasks, list):
                raise ValueError("Tasks.json must contain a list.")

            return tasks

    except FileNotFoundError:
        SAVE_TASKS([])
        return []

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in Tasks.json at line {error.lineno}, "
            f"column {error.colno}. Check the file before continuing."
        )


# Save tasks
def SAVE_TASKS(tasks):

    with open(FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)


# Display one task
def PRINT_TASK(task):

    print("-" * 45)
    print(f"ID          : {task['ID']}")
    print(f"Task        : {task['task name']}")
    print(f"Description : {task['description']}")
    print(f"Created     : {task['creation_date']}")
    print(f"Status      : {task['status']}")
    print("-" * 45)


# Create a task
def CREATE_TASK(taskname, description):

    if not taskname.strip():
        return "Please enter a task name."

    tasks = LOAD_TASKS()

    new_id = max(
        [int(task["ID"]) for task in tasks],
        default=0
    ) + 1

    creation_date = dt.datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    new_task = {
        "ID": new_id,
        "task name": taskname,
        "description": description,
        "creation_date": creation_date,
        "status": "in_progress"
    }

    tasks.append(new_task)

    SAVE_TASKS(tasks)

    return f"Task added successfully (ID: {new_id})"


# Get all tasks or filter by status
def GET_ALL_TASKS(status=None):

    tasks = LOAD_TASKS()

    if not tasks:
        print("No tasks found.")
        return

    if status:
        status = status.lower().replace("-", "_")

    found = False

    for task in tasks:

        if status is None or status == "all" or task["status"] == status:

            PRINT_TASK(task)
            found = True

    if not found:
        print("No matching tasks found.")


# Get in-progress tasks
def GET_NOT_DONE_TASKS(status="in_progress"):

    GET_ALL_TASKS(status)


# Get completed tasks
def GET_DONE_TASKS():

    GET_ALL_TASKS("done")


# Update task status
def UPDATE_TASK(task_id, status):

    tasks = LOAD_TASKS()

    try:
        task_id = int(task_id)
    except (ValueError, TypeError):
        return "Invalid task ID."

    status = status.lower().replace("-", "_")

    if status not in ["in_progress", "done"]:
        return "Invalid status. Use in-progress or done."

    for task in tasks:

        if task_id == int(task["ID"]):

            task["status"] = status

            SAVE_TASKS(tasks)

            return f"Task updated successfully (ID: {task_id})"

    return f"Task with ID {task_id} not found."


# Delete task
def DELETE_TASK(task_id):

    tasks = LOAD_TASKS()

    try:
        task_id = int(task_id)
    except (ValueError, TypeError):
        return "Invalid task ID."

    for task in tasks:

        if task_id == int(task["ID"]):

            tasks.remove(task)

            SAVE_TASKS(tasks)

            return f"Task deleted successfully (ID: {task_id})"

    return f"Task with ID {task_id} not found."

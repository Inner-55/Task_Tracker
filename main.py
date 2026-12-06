import tasks_handler as task
print("=" * 45)
print("              TASK TRACKER")
print("=" * 45)

print("""
Available Commands:

  add                  Create a new task
  list                 Display all tasks
  list in-progress     Display active tasks
  list done            Display completed tasks
  update               Update a task
  delete               Delete a task
  mark-in-progress     Start a task
  mark-done            Complete a task
  help                 Show commands
  exit                 Close Task Tracker
""")

print("=" * 45)

while True:

    user_input = input("task-cli> ").strip().lower()

    match user_input:

        case "add":
            task_name = input("Enter task name: ")
            task_description = input("Enter task description: ")

            created_task = task.CREATE_TASK(
                task_name,
                task_description
            )

            print(created_task)

        case "list":
            print("Displaying all tasks...")
            task.GET_ALL_TASKS()

        case "list in-progress":
            print("Displaying in-progress tasks...")
            task.GET_NOT_DONE_TASKS("in_progress")

        case "list done":
            print("Displaying completed tasks...")
            task.GET_DONE_TASKS("done")

        case "update":
            task_id = input("Enter task ID: ")
            new_name = input("Enter new task name: ")

            task.UPDATE_TASK(task_id, new_name)

        case "delete":
            task_id = input("Enter task ID: ")

            task.DELETE_TASK(task_id)

        case "mark-in-progress":
            task_id = input("Enter task ID: ")

            task.UPDATE_TASK(task_id, "in_progress")

        case "mark-done":
            task_id = int(input("Enter task ID: "))

            task.UPDATE_TASK(task_id, "done")

        case "help":
            print("Available commands: add, list, update, delete,")
            print("mark-in-progress, mark-done, help, exit")

        case "exit":
            print("Closing Task Tracker...")
            break

        case _:
            print("Invalid command. Type 'help' for available commands.")

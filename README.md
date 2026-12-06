# Task Tracker CLI

A simple command-line Task Tracker built with Python. This project allows users to create, list, update, and delete tasks while storing task information locally in a JSON file.

## Project Links

- **Roadmap.sh Challenge:** https://roadmap.sh/projects/task-tracker
- **GitHub Repository:** https://github.com/Inner-55/Task_Tracker

## Features

- **Add Tasks:** Create tasks with a name and description.
- **List Tasks:** Display all saved tasks.
- **Filter Tasks:** View tasks by their status.
- **Update Status:** Mark tasks as in-progress or done.
- **Delete Tasks:** Remove tasks using their unique ID.
- **Persistent Storage:** Store task information in a local JSON file.
- **Automatic ID Generation:** Assign a unique ID to every new task.

## Technologies Used

- Python
- JSON
- File Handling
- Match-Case Statements
- CRUD Operations

## Project Structure

```text
Task_Tracker/
│
├── main.py
├── tasks_handler.py
├── Tasks.json
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Handles user input and command execution. |
| `tasks_handler.py` | Contains task management and CRUD functions. |
| `Tasks.json` | Stores task information. |

## Getting Started

### Prerequisites

- Python 3.10 or higher.

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Inner-55/Task_Tracker.git
```

2. Navigate to the project directory:

```bash
cd Task_Tracker
```

3. Run the application:

```bash
python main.py
```

No external Python packages are required.

## Available Commands

| Command | Description |
|---|---|
| `add` | Create a new task. |
| `list` | Display all tasks. |
| `list in-progress` | Display tasks currently in progress. |
| `list done` | Display completed tasks. |
| `mark-in-progress` | Mark a task as in-progress. |
| `mark-done` | Mark a task as completed. |
| `delete` | Delete a task by ID. |
| `help` | Display available commands. |
| `exit` | Exit the application. |

## Example Usage

### Adding a Task

```text
task-cli> add

Enter task name: Learn Python
Enter task description: Practice CRUD operations

Task added successfully (ID: 1)
```

### Marking a Task as Done

```text
task-cli> mark-done

Enter task ID: 1

Task updated successfully (ID: 1)
```

### Listing Completed Tasks

```text
task-cli> list done

---------------------------------------------
ID          : 1
Task        : Learn Python
Description : Practice CRUD operations
Status      : done
---------------------------------------------
```

## Task Data Structure

Tasks are stored in `Tasks.json` using the following JSON structure:

```json
[
    {
        "ID": 1,
        "task name": "Learn Python",
        "description": "Practice CRUD operations",
        "creation_date": "2026-12-06 20:00:00",
        "status": "done"
    }
]
```

### Task Statuses

The application supports two task statuses:

- `in_progress` - Task is currently being worked on.
- `done` - Task has been completed.

## Concepts Practiced

This project was developed to practice fundamental Python programming concepts:

- Functions and modular programming.
- Lists and dictionaries.
- Loops and conditional statements.
- Match-case statements.
- JSON serialization and deserialization.
- File handling.
- CRUD operations.
- Exception handling.

## Future Improvements

- Add the ability to update task names and descriptions.
- Add task creation and completion statistics.
- Add due dates and task priorities.
- Improve command parsing to support arguments in a single command.
- Add automated unit tests.

## License

This project is open-source and available for learning and personal use.

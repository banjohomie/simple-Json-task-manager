# JSON Task Manager

A simple command-line task manager written in Python.
The application stores tasks in a JSON file and allows users to add, view, complete, edit, and delete tasks.

## Features

* Add new tasks
* View all tasks
* Mark tasks as completed
* Edit task titles
* Delete tasks
* Save tasks to a JSON file
* Load tasks after restarting the program
* Validate task IDs and user input
* Handle empty or invalid JSON files

## Technologies

* Python 3
* Built-in `json` module
* Built-in `pathlib` module

No external packages are required.

## Project Structure

```text
json-task-manager/
├── main.py
├── tasks.json
└── README.md
```

## Task Structure

Each task is stored as a JSON object:

```json
{
  "id": 1,
  "title": "Learn JSON",
  "done": false
}
```

The `tasks.json` file contains a list of task objects:

```json
[
  {
    "id": 1,
    "title": "Learn JSON",
    "done": true
  },
  {
    "id": 2,
    "title": "Upload project to GitHub",
    "done": false
  }
]
```

## How to Run

1. Make sure Python 3 is installed.

2. Clone the repository:

```bash
git clone https://github.com/banjohomie/json-task-manager.git
```

3. Open the project directory:

```bash
cd json-task-manager
```

4. Run the program:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

## Menu

```text
1. Show tasks
2. Add task
3. Complete task
4. Delete task
5. Edit task
6. Exit
```

## Example

```text
1. Show tasks
2. Add task
3. Complete task
4. Delete task
5. Edit task
6. Exit

Choose: 2
Input task: Learn JSON
Task added
```

After adding the task, it is automatically saved to `tasks.json`.

```text
Choose: 1
1. Learn JSON ❌
```

After completing the task:

```text
Choose: 3
Input ID: 1
Task completed
```

The output becomes:

```text
1. Learn JSON ✅
```

## Possible Improvements

* Add task priorities
* Add creation dates
* Filter completed and active tasks
* Search tasks by title
* Add automated tests
* Build a graphical interface

## License

This project is available for educational and portfolio purposes.

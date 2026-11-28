# TaskTrack

**Task and Productivity Manager | Python Programming | Semester I Capstone**

TaskTrack is a small terminal-based Python program for keeping daily tasks in one place. It can add, display, update, delete and search tasks. It also shows a basic productivity summary and creates charts from the saved records.

## Team members

- Raj Gupta
- Ehsaas Gupta

K.R. Mangalam University | B.Tech CSE | School of Engineering & Technology

## Features

- Add a task with category, priority, due date and estimated time.
- View all saved tasks in a simple table.
- Update task details and change the task status.
- Delete a task after confirmation.
- Search by task name, category or status.
- Store records in `tasks.csv` so they remain after the program closes.
- View totals for completed, pending and in-progress tasks.
- Calculate the completion rate.
- Generate three charts: task status, tasks by category and daily completion trend.
- Check common input errors such as empty names, invalid dates and invalid time values.

## Tools used

| Tool | Use in the project |
|---|---|
| Python | Main program and menu |
| `csv` module | Reading and saving task records |
| Pandas | Working with task data and calculating totals |
| Matplotlib | Creating the charts |

## Project files

```text
TaskTrack/
|
|-- main.py                 # Main program and task operations
|-- tasks.csv               # Saved task records / sample data
|-- requirements.txt        # Required Python libraries
|-- README.md               # Project information and run steps
|-- test_results.txt        # Latest automated test output
|-- charts/                 # Charts created by the program
|   |-- task_status.png
|   |-- tasks_by_category.png
|   `-- daily_completion.png
|-- tests/
|   `-- test_tasktrack.py   # Basic checks for input validation
`-- docs/
    |-- ProjectPlan.md
    `-- TestCases.md
```

The `docs` folder also contains the project report (PDF) and the editable presentation (PowerPoint).

## Requirements

- Python 3.10 or later
- Internet connection only while installing the libraries (the program itself runs locally)

## Run on Windows

1. Download or clone this repository.
2. Open the `TaskTrack` folder in VS Code or a terminal.
3. Install the required libraries:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Start the program:

   ```powershell
   py main.py
   ```

5. Select an option from the menu and follow the prompts.

## Run the tests

From the project folder, run:

```powershell
py -m unittest discover -s tests -v
```

## Task record fields

| Field | What it stores |
|---|---|
| Task ID | A number used to identify each task |
| Task Name | Short description of the task |
| Category | For example, Study, Project or Personal |
| Priority | Low, Medium or High |
| Status | Pending, In Progress or Completed |
| Created Date | Date when the task was added |
| Due Date | Target date for the task |
| Estimated Minutes | Approximate time planned for the task |
| Completed On | Date when the task was marked completed |

Dates use `YYYY-MM-DD` format. Estimated minutes must be a positive whole number.

## How the productivity summary works

The completion rate is calculated as:

`(Completed tasks / Total tasks) * 100`

The planned minutes shown for completed tasks are the estimates entered for those tasks. They are not actual time-tracking measurements.

## Notes

The included `tasks.csv` has sample records so the menu and charts can be tried immediately. You can edit or remove the sample rows and enter your own tasks. Keep the first row (the column headings) unchanged.

TaskTrack is a local, single-user terminal application. It does not currently have user accounts, cloud syncing, reminders or a graphical interface. Charts are saved as PNG files inside the `charts` folder.

## Possible future improvements

- Add due-date reminders.
- Add weekly or monthly reports.
- Build a simple graphical interface.
- Add an export option for filtered task lists.

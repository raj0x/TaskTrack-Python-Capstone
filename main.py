"""TaskTrack - a simple task and productivity manager.

Run the program with:  py main.py
"""

import csv
import os
from datetime import datetime

import pandas as pd
import matplotlib.pyplot as plt

# Keep the data and charts beside this Python file.
FOLDER = os.path.dirname(os.path.abspath(__file__))
TASK_FILE = os.path.join(FOLDER, "tasks.csv")
CHART_FOLDER = os.path.join(FOLDER, "charts")

COLUMNS = [
    "Task ID", "Task Name", "Category", "Priority", "Status",
    "Created Date", "Due Date", "Estimated Minutes", "Completed On"
]

PRIORITIES = ["Low", "Medium", "High"]
STATUSES = ["Pending", "In Progress", "Completed"]


# -------------------- File handling --------------------
def load_tasks():
    """Read task records from the CSV file."""
    if not os.path.exists(TASK_FILE):
        save_tasks([])
        return []

    try:
        with open(TASK_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except (OSError, csv.Error) as error:
        print("Could not open tasks.csv:", error)
        return []


def save_tasks(tasks):
    """Save the complete task list to the CSV file."""
    try:
        with open(TASK_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(tasks)
        return True
    except OSError as error:
        print("Could not save tasks.csv:", error)
        return False


# -------------------- Input and validation --------------------
def valid_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except (TypeError, ValueError):
        return False


def validate_task(task):
    """Return a list of problems found in one task record."""
    errors = []

    if not task.get("Task Name", "").strip():
        errors.append("Task name cannot be empty.")

    if not task.get("Category", "").strip():
        errors.append("Category cannot be empty.")

    if task.get("Priority") not in PRIORITIES:
        errors.append("Choose Low, Medium or High for priority.")

    if task.get("Status") not in STATUSES:
        errors.append("Choose Pending, In Progress or Completed for status.")

    created = task.get("Created Date", "")
    due = task.get("Due Date", "")
    if not valid_date(created):
        errors.append("Created date must use YYYY-MM-DD format.")
    if not valid_date(due):
        errors.append("Due date must use YYYY-MM-DD format.")
    if valid_date(created) and valid_date(due) and due < created:
        errors.append("Due date cannot be before the created date.")

    try:
        minutes = int(task.get("Estimated Minutes", "0"))
        if minutes <= 0:
            errors.append("Estimated minutes must be greater than zero.")
    except (TypeError, ValueError):
        errors.append("Estimated minutes must be a whole number.")

    if task.get("Status") == "Completed" and not valid_date(task.get("Completed On", "")):
        errors.append("A completed task needs a valid completion date.")

    return errors


def next_task_id(tasks):
    numbers = []
    for task in tasks:
        try:
            numbers.append(int(task["Task ID"]))
        except (KeyError, ValueError):
            pass
    return str(max(numbers) + 1) if numbers else "1001"


def ask_date(prompt):
    while True:
        value = input(prompt).strip()
        if valid_date(value):
            return value
        print("Please enter a date in YYYY-MM-DD format.")


def ask_minutes():
    while True:
        value = input("Estimated time (minutes): ").strip()
        try:
            minutes = int(value)
            if minutes > 0:
                return str(minutes)
        except ValueError:
            pass
        print("Enter a positive whole number, for example 45.")


def ask_priority():
    options = {"1": "Low", "2": "Medium", "3": "High"}
    while True:
        print("1. Low   2. Medium   3. High")
        choice = input("Priority: ").strip()
        if choice in options:
            return options[choice]
        print("Choose 1, 2 or 3.")


def ask_status():
    options = {"1": "Pending", "2": "In Progress", "3": "Completed"}
    while True:
        print("1. Pending   2. In Progress   3. Completed")
        choice = input("Status: ").strip()
        if choice in options:
            return options[choice]
        print("Choose 1, 2 or 3.")


# -------------------- Task operations --------------------
def show_tasks(tasks):
    if not tasks:
        print("\nThere are no tasks to display.")
        return

    print("\n" + "-" * 91)
    print(f"{'ID':<6}{'TASK NAME':<27}{'CATEGORY':<15}{'PRIORITY':<10}{'STATUS':<16}{'DUE DATE':<12}")
    print("-" * 91)
    for task in tasks:
        name = task.get("Task Name", "")[:25]
        category = task.get("Category", "")[:13]
        print(
            f"{task.get('Task ID', ''):<6}{name:<27}{category:<15}"
            f"{task.get('Priority', ''):<10}{task.get('Status', ''):<16}"
            f"{task.get('Due Date', ''):<12}"
        )
    print("-" * 91)


def add_task(tasks):
    print("\nADD A TASK")
    task = {
        "Task ID": next_task_id(tasks),
        "Task Name": input("Task name: ").strip(),
        "Category": input("Category (Study, Project, Personal...): ").strip(),
        "Priority": ask_priority(),
        "Status": "Pending",
        "Created Date": datetime.now().strftime("%Y-%m-%d"),
        "Due Date": ask_date("Due date (YYYY-MM-DD): "),
        "Estimated Minutes": ask_minutes(),
        "Completed On": ""
    }

    errors = validate_task(task)
    if errors:
        print("\nTask was not added:")
        for error in errors:
            print("-", error)
        return

    tasks.append(task)
    if save_tasks(tasks):
        print("Task added. ID:", task["Task ID"])


def find_task(tasks, task_id):
    for task in tasks:
        if task.get("Task ID") == task_id:
            return task
    return None


def update_task(tasks):
    task_id = input("Enter the task ID to update: ").strip()
    task = find_task(tasks, task_id)
    if task is None:
        print("Task ID not found.")
        return

    print("1. Task name  2. Category  3. Priority")
    print("4. Status     5. Due date  6. Estimated minutes")
    choice = input("Which detail do you want to change? ").strip()
    updated = task.copy()

    if choice == "1":
        updated["Task Name"] = input("New task name: ").strip()
    elif choice == "2":
        updated["Category"] = input("New category: ").strip()
    elif choice == "3":
        updated["Priority"] = ask_priority()
    elif choice == "4":
        updated["Status"] = ask_status()
        if updated["Status"] == "Completed":
            updated["Completed On"] = datetime.now().strftime("%Y-%m-%d")
        else:
            updated["Completed On"] = ""
    elif choice == "5":
        updated["Due Date"] = ask_date("New due date (YYYY-MM-DD): ")
    elif choice == "6":
        updated["Estimated Minutes"] = ask_minutes()
    else:
        print("Invalid selection.")
        return

    errors = validate_task(updated)
    if errors:
        print("\nChange was not saved:")
        for error in errors:
            print("-", error)
        return

    task.update(updated)
    if save_tasks(tasks):
        print("Task updated successfully.")


def delete_task(tasks):
    task_id = input("Enter the task ID to delete: ").strip()
    task = find_task(tasks, task_id)
    if task is None:
        print("Task ID not found.")
        return

    confirm = input(f"Delete '{task['Task Name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        if save_tasks(tasks):
            print("Task deleted.")
    else:
        print("Delete cancelled.")


def search_tasks(tasks):
    query = input("Search by task name, category or status: ").strip().lower()
    if not query:
        print("Enter a word to search for.")
        return

    matches = []
    for task in tasks:
        text = (task.get("Task Name", "") + " " +
                task.get("Category", "") + " " +
                task.get("Status", "")).lower()
        if query in text:
            matches.append(task)

    show_tasks(matches)


# -------------------- Productivity analysis --------------------
def load_data():
    try:
        return pd.read_csv(TASK_FILE)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame(columns=COLUMNS)


def show_summary():
    data = load_data()
    if data.empty:
        print("\nNo task data is available yet.")
        return

    total = len(data)
    completed = int((data["Status"] == "Completed").sum())
    in_progress = int((data["Status"] == "In Progress").sum())
    pending = int((data["Status"] == "Pending").sum())
    rate = completed / total * 100 if total else 0

    print("\nPRODUCTIVITY SUMMARY")
    print("-" * 35)
    print("Total tasks       :", total)
    print("Completed tasks   :", completed)
    print("In progress tasks :", in_progress)
    print("Pending tasks     :", pending)
    print(f"Completion rate   : {rate:.1f}%")

    # This is an estimate stored by the user, not a time measurement.
    if completed:
        minutes = pd.to_numeric(
            data.loc[data["Status"] == "Completed", "Estimated Minutes"],
            errors="coerce"
        ).fillna(0).sum()
        print(f"Planned time for completed tasks: {minutes:.0f} minutes")
    print()


def create_charts():
    data = load_data()
    if data.empty:
        print("No task data is available for charts.")
        return

    os.makedirs(CHART_FOLDER, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})

    # Chart 1: number of tasks in each status.
    status_order = ["Completed", "In Progress", "Pending"]
    status_counts = data["Status"].value_counts().reindex(status_order, fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(status_counts.index, status_counts.values,
                  color=["#6D8264", "#D5A65A", "#C97968"], width=0.58)
    ax.set_title("Task Status", loc="left", fontsize=16, weight="bold", pad=14)
    ax.set_ylabel("Number of tasks")
    ax.set_ylim(0, max(int(status_counts.max()) + 2, 3))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                str(int(bar.get_height())), ha="center", weight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, "task_status.png"), dpi=180, facecolor="white")
    plt.close(fig)

    # Chart 2: task count for each category.
    category_counts = data["Category"].fillna("Other").value_counts().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.barh(category_counts.index, category_counts.values,
                   color="#7C9690", height=0.58)
    ax.set_title("Tasks by Category", loc="left", fontsize=16, weight="bold", pad=14)
    ax.set_xlabel("Number of tasks")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)
    for bar in bars:
        ax.text(bar.get_width() + 0.08, bar.get_y() + bar.get_height()/2,
                str(int(bar.get_width())), va="center", weight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, "tasks_by_category.png"), dpi=180, facecolor="white")
    plt.close(fig)

    # Chart 3: completed tasks grouped by completion date.
    completed = data[data["Status"] == "Completed"].copy()
    completed["Completed On"] = pd.to_datetime(completed["Completed On"], errors="coerce")
    daily = completed.dropna(subset=["Completed On"]).groupby("Completed On").size().sort_index()

    fig, ax = plt.subplots(figsize=(8, 4.5))
    if not daily.empty:
        ax.plot(daily.index, daily.values, marker="o", linewidth=2.3, color="#6D8264")
        ax.fill_between(daily.index, daily.values, color="#6D8264", alpha=0.12)
        ax.tick_params(axis="x", rotation=25)
        ax.set_ylabel("Tasks completed")
    else:
        ax.text(0.5, 0.5, "No completed task dates available",
                ha="center", va="center", transform=ax.transAxes)
    ax.set_title("Daily Completion Trend", loc="left", fontsize=16, weight="bold", pad=14)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, "daily_completion.png"), dpi=180, facecolor="white")
    plt.close(fig)

    print("Three charts have been saved in the charts folder.")


# -------------------- Main menu --------------------
def show_menu():
    print("\n" + "=" * 48)
    print("                    TASKTRACK")
    print("             Task and Productivity Manager")
    print("=" * 48)
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Search tasks")
    print("6. View productivity summary")
    print("7. Generate productivity charts")
    print("8. Exit")
    print("=" * 48)


def main():
    tasks = load_tasks()
    print("Welcome to TaskTrack!")

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            show_summary()
        elif choice == "7":
            create_charts()
        elif choice == "8":
            print("Your tasks are saved. Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()

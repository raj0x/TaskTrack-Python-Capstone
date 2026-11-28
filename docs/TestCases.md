# Testing Notes

| No. | Test | Expected result |
|---:|---|---|
| 1 | Add a task with valid details | Task is added to `tasks.csv` |
| 2 | View all tasks | Saved records are displayed |
| 3 | Update an existing task | Updated value is saved |
| 4 | Delete a task and confirm | Task is removed from the CSV file |
| 5 | Cancel a deletion | Task remains in the file |
| 6 | Search for a word | Matching task records are displayed |
| 7 | Enter an invalid menu option | An error message is displayed |
| 8 | Enter an empty task name | The task is rejected |
| 9 | Enter an invalid date | The program asks for a valid date |
| 10 | Enter zero or text for estimated minutes | The program asks for a positive whole number |
| 11 | View the productivity summary | Counts and completion rate are displayed |
| 12 | Generate charts | Three PNG charts are saved |

Run automated checks from the project folder with:

```powershell
py -m unittest discover -s tests -v
```

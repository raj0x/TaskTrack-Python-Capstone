# Project Plan

## Problem
Students often keep assignments, revision work and personal tasks in different places. It can be difficult to see what is finished and what is still pending.

## Aim
To make a simple Python program that stores tasks in a CSV file and gives a basic view of task progress.

## Main objectives
1. Store task information in a structured format.
2. Add, display, update, delete and search task records.
3. Keep records after the program closes by using CSV file handling.
4. Use Pandas to calculate productivity figures.
5. Use Matplotlib to create charts from the saved task data.
6. Check common input mistakes and show useful messages.

## Application flow
Start the program -> read `tasks.csv` -> display the menu -> perform the selected operation -> save changes when needed -> return to the menu -> exit.

## Data fields
Task ID, task name, category, priority, status, created date, due date, estimated minutes and completion date.

## Storage choice
CSV was selected because it is simple to read, edit and open in spreadsheet software. The project uses Python's built-in `csv` module for saving and loading task records.

# Python CLI Todo App

A simple command-line Todo List application built with Python. This app allows users to manage their tasks directly from the terminal.

## Features

- Add new tasks with optional description, priority (1-High, 2-Low, 3-Medium), and due date
- List all tasks with their status
- Mark tasks as complete or incomplete
- Update existing tasks
- Delete tasks
- Search tasks by keyword (in title or description)
- Filter tasks by status (completed or pending)
- Persistent storage using JSON file

## Dependencies

- Python 3.8+
- colorama (for colored output in terminals)

Install dependencies: `pip install colorama`

## Usage

The app presents a menu with the following options:
1. Add task
2. List tasks
3. Mark task complete
4. Update task
5. Delete task
6. Search tasks
7. Filter tasks
0. Exit

Follow the prompts to interact with your todo list.

## Project Structure

- `main.py`: Main application file with the menu loop
- `tasks.py`: Contains functions for task operations
- `storage.py`: Handles loading and saving tasks to/from JSON file
- `README.md`: This file

## Bonus Features Implemented

- File-based persistence (Level 2)
- Optional description, priority (numbered input), and due date for tasks
- Search tasks by keyword
- Filter tasks by completion status
- Colored output for incomplete tasks (red "Not Done" status)
- Tabular display for better readability
- Basic error handling for invalid inputs

## Use of AI Assistant

This project was developed with the assistance of GitHub Copilot (as an alternative to Gemini CLI). Copilot helped generate initial code structures, suggest improvements, and debug issues. All code was reviewed and modified by the developer to ensure understanding and correctness.
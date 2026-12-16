# Joey-s-Task-Checker

Joey's Task Checker is a small task list built with Python and Tkinter.

## Run

```sh
python3 task_list.py
```

Add a task with the entry and **Add Task** button, or press Enter. Select a task
to mark it done or delete it. **Clear All** removes the full list after
confirmation.

Use **Import from JSON** to choose a JSON file. The file should contain task
names mapped to due dates, for example:

```json
{
  "finish homework": "2026-12-20",
  "buy groceries": "2026-12-21"
}
```

Imported tasks are added to the current list. Tasks are kept in memory for the
current run of the app.

# Persistant Task List
#By Joseph Hinson

import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import json


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Joey's Task Checker")
        self.root.geometry("640x480")
        self.root.minsize(540, 400)
        self.root.configure(bg="#f0f0f0")

        self.task = []
        self.setup_ui()

    def setup_ui(self):
        title_label = tk.Label(
            self.root,
            text="Joey's Task Checker",
            font=("Helvetica", 16, "bold"),
            bg="#5377c5",
        )
        title_label.pack(pady=(12, 8))

        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(fill=tk.X, padx=16, pady=8)
        input_frame.columnconfigure(0, weight=1)

        self.task_entry = tk.Entry(input_frame, font=("Helvetica", 12))
        self.task_entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.task_entry.bind("<Return>", lambda _event: self.add_task())

        add_button = tk.Button(
            input_frame,
            text="Add Task",
            command=self.add_task,
            font=("Helvetica", 12),
        )
        add_button.grid(row=0, column=1)

        list_frame = tk.Frame(self.root, bg="#f0f0f0")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=8)
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)

        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Helvetica", 12),
            selectmode=tk.SINGLE,
        )
        self.task_listbox.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(list_frame, command=self.task_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.task_listbox.config(yscrollcommand=scrollbar.set)

        self.info_label = tk.Label(
            self.root,
            text="No tasks added yet.",
            font=("Helvetica", 12),
            bg="#5eb16c",
        )
        self.info_label.pack(pady=4)

        button_frame = tk.Frame(self.root, bg="#bb1e1e")
        button_frame.pack(pady=(4, 12))

        delete_button = tk.Button(
            button_frame,
            text="Delete Task",
            command=self.delete_task,
            font=("Helvetica", 12),
        )
        delete_button.pack(side=tk.LEFT, padx=5)

        mark_as_done_button = tk.Button(
            button_frame,
            text="Mark as Done",
            command=self.mark_done,
            font=("Helvetica", 12),
        )
        mark_as_done_button.pack(side=tk.LEFT, padx=5)

        import_from_json = tk.Button(
            button_frame,
            text="Import from JSON",
            command=self.import_from_json,
            font=("Helvetica", 12),
        )
        import_from_json.pack(side=tk.LEFT, padx=5)

        clear_button = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all_tasks,
            font=("Helvetica", 12),
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        save_button = tk.Button(
            button_frame,
            text="Save to JSON",
            command=self.save_To_JSON,
            font=("Helvetica", 12),
        )
        save_button.pack(side=tk.LEFT, padx=5)

    def save_To_JSON(self):
        file_path = filedialog.asksaveasfilename(
            parent=self.root,
            title="Save tasks to JSON",
            defaultextension=".json",
            filetypes=(("JSON files", "*.json"), ("All files", "*.*")),
        )
        if not file_path:
            return

        data = {task["task"]: "Done" if task["done"] else "Pending" for task in self.task}
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
            messagebox.showinfo("Save Successful", f"Tasks saved to {file_path}")
        except OSError as error:
            messagebox.showerror("Save Error", f"Could not save tasks: {error}")

    def refresh_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for index, task in enumerate(self.task, start=1):
            status = "Done" if task["done"] else "Pending"
            display_text = f"{index}. {task['task']} - {status}"
            self.task_listbox.insert(tk.END, display_text)
        completed_count = sum(task["done"] for task in self.task)
        if self.task:
            self.info_label.config(
                text=f"{len(self.task)} task(s) | {completed_count} completed"
            )
        else:
            self.info_label.config(text="No tasks added yet.")

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            self.task.append({"task": task_text, "done": False})
            self.task_entry.delete(0, tk.END)
            self.refresh_listbox()
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def get_selected_index(self):
        selected_indices = self.task_listbox.curselection()
        if selected_indices:
            return selected_indices[0]
        else:
            messagebox.showwarning("Selection Error", "Please select a task.")
            return None

    def mark_done(self):
        index = self.get_selected_index()
        if index is not None:
            self.task[index]["done"] = True
            self.refresh_listbox()

    def delete_task(self):
        index = self.get_selected_index()
        if index is not None:
            del self.task[index]
            self.refresh_listbox()

    def clear_all_tasks(self):
        if not self.task:
            messagebox.showinfo("No Tasks", "There are no tasks to clear.")
            return

        if messagebox.askyesno("Clear All Tasks", "Are you sure you want to clear all tasks?"):
            self.task.clear()
            self.refresh_listbox()

    def import_from_json(self):
        file_path = filedialog.askopenfilename(
            parent=self.root,
            title="Import tasks from JSON",
            filetypes=(("JSON files", "*.json"), ("All files", "*.*")),
        )
        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, dict) or not all(
                isinstance(task, str) and isinstance(due_date, (str, int, float))
                for task, due_date in data.items()
            ):
                raise ValueError("Expected a JSON object with task names and due dates.")
        except (json.JSONDecodeError, UnicodeDecodeError, OSError, ValueError) as error:
            messagebox.showerror("Import Error", f"Could not import tasks: {error}")
            return

        for task, due_date in data.items():
            self.task.append({"task": f"{task} (Due: {due_date})", "done": False})
        self.refresh_listbox()

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()


    

    


        




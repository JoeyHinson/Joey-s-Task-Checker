# Persistant Task List
#By Joseph Hinson

import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
import json
import os


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Joey's Task Checker")
        self.root.geometry("700x550")
        self.root.minsize(600, 450)
        self.root.configure(bg="#f0f0f0")

        # Load the logo image
        try:
            self.logo_image = tk.PhotoImage(file="south.png")
        except tk.TclError:
            self.logo_image = None

        self.task = []
        self.setup_ui()

    def setup_ui(self):
        # Title frame with logo
        title_frame = tk.Frame(self.root, bg="#5377c5", height=60)
        title_frame.pack(fill=tk.X, padx=10, pady=10)
        title_frame.pack_propagate(False)

        if self.logo_image:
            logo_label = tk.Label(title_frame, image=self.logo_image, bg="#5377c5")
            logo_label.pack(side=tk.LEFT, padx=(10, 5))

        title_label = tk.Label(
            title_frame,
            text="Joey's Task Checker",
            font=("Helvetica", 16, "bold"),
            bg="#5377c5",
            fg="white"
        )
        title_label.pack(side=tk.LEFT)

        # Input frame
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(fill=tk.X, padx=16, pady=8)
        input_frame.columnconfigure(0, weight=1)

        self.task_entry = tk.Entry(input_frame, font=("Helvetica", 12))
        self.task_entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.task_entry.bind("<Return>", lambda _event: self.add_task())

        # Priority selection
        priority_label = tk.Label(input_frame, text="Priority:", font=("Helvetica", 10), bg="#f0f0f0")
        priority_label.grid(row=1, column=0, sticky="w", padx=(0, 5), pady=(5, 0))
        
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(input_frame, textvariable=self.priority_var, 
                                    values=["Low", "Medium", "High"], state="readonly", width=10)
        priority_combo.grid(row=1, column=0, sticky="w", padx=(50, 0), pady=(5, 0))

        # Due date entry
        due_date_label = tk.Label(input_frame, text="Due Date (YYYY-MM-DD):", font=("Helvetica", 10), bg="#f0f0f0")
        due_date_label.grid(row=2, column=0, sticky="w", padx=(0, 5), pady=(5, 0))
        
        self.due_date_entry = tk.Entry(input_frame, font=("Helvetica", 10))
        self.due_date_entry.grid(row=2, column=0, sticky="w", padx=(130, 0), pady=(5, 0))

        add_button = tk.Button(
            input_frame,
            text="Add Task",
            command=self.add_task,
            font=("Helvetica", 12),
            bg="#4CAF50",
            fg="white"
        )
        add_button.grid(row=0, column=1, rowspan=3, sticky="nsew", padx=(8, 0), pady=(0, 5))

        # Task list frame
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

        # Info label
        self.info_label = tk.Label(
            self.root,
            text="No tasks added yet.",
            font=("Helvetica", 12),
            bg="#5eb16c",
        )
        self.info_label.pack(pady=4)

        # Button frame
        button_frame = tk.Frame(self.root, bg="#bb1e1e")
        button_frame.pack(pady=(4, 12))

        delete_button = tk.Button(
            button_frame,
            text="Delete Task",
            command=self.delete_task,
            font=("Helvetica", 12),
            bg="#f44336",
            fg="white"
        )
        delete_button.pack(side=tk.LEFT, padx=5)

        mark_as_done_button = tk.Button(
            button_frame,
            text="Mark as Done",
            command=self.mark_done,
            font=("Helvetica", 12),
            bg="#2196F3",
            fg="white"
        )
        mark_as_done_button.pack(side=tk.LEFT, padx=5)

        import_from_json = tk.Button(
            button_frame,
            text="Import from JSON",
            command=self.import_from_json,
            font=("Helvetica", 12),
            bg="#FF9800",
            fg="white"
        )
        import_from_json.pack(side=tk.LEFT, padx=5)

        clear_button = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all_tasks,
            font=("Helvetica", 12),
            bg="#9E9E9E",
            fg="white"
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        save_button = tk.Button(
            button_frame,
            text="Save to JSON",
            command=self.save_to_json,
            font=("Helvetica", 12),
            bg="#4CAF50",
            fg="white"
        )
        save_button.pack(side=tk.LEFT, padx=5)

    def save_to_json(self):
        file_path = filedialog.asksaveasfilename(
            parent=self.root,
            title="Save tasks to JSON",
            defaultextension=".json",
            filetypes=(("JSON files", "*.json"), ("All files", "*.*")),
        )
        if not file_path:
            return

        # Create a list of task dictionaries for saving
        data = []
        for task in self.task:
            data.append({
                "task": task["task"], 
                "done": task["done"],
                "priority": task["priority"],
                "due_date": task["due_date"]
            })
        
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
            priority = task["priority"]
            due_date = task["due_date"] if task["due_date"] else "No due date"
            
            # Color code based on priority
            if priority == "High":
                color = "#ffcdd2"  # Light red
            elif priority == "Medium":
                color = "#fff9c4"  # Light yellow
            else:  # Low
                color = "#e8f5e9"  # Light green
                
            display_text = f"{index}. {task['task']} - {status} | Priority: {priority} | Due: {due_date}"
            self.task_listbox.insert(tk.END, display_text)
            
            # Apply color to the item
            if index <= self.task_listbox.size():
                self.task_listbox.itemconfig(tk.END, bg=color)
                
        completed_count = sum(task["done"] for task in self.task)
        if self.task:
            self.info_label.config(
                text=f"{len(self.task)} task(s) | {completed_count} completed"
            )
        else:
            self.info_label.config(text="No tasks added yet.")

    def add_task(self):
        task_text = self.task_entry.get().strip()
        
        # Input validation
        if not task_text:
            messagebox.showwarning("Input Error", "Please enter a task.")
            return
            
        # Get priority and due date
        priority = self.priority_var.get()
        due_date = self.due_date_entry.get().strip()
        
        # Validate due date format if provided
        if due_date and not self.is_valid_date(due_date):
            messagebox.showwarning("Input Error", "Please enter a valid due date (YYYY-MM-DD).")
            return
        
        # Create task with priority and due date
        task_data = {
            "task": task_text,
            "done": False,
            "priority": priority,
            "due_date": due_date if due_date else ""
        }
        
        self.task.append(task_data)
        self.task_entry.delete(0, tk.END)
        self.due_date_entry.delete(0, tk.END)
        self.refresh_listbox()

    def is_valid_date(self, date_string):
        """Validate date format YYYY-MM-DD"""
        try:
            from datetime import datetime
            datetime.strptime(date_string, "%Y-%m-%d")
            return True
        except ValueError:
            return False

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
            
    def get_selected_index(self):
        selected_indices = self.task_listbox.curselection()
        if selected_indices:
            return selected_indices[0]
        else:
            messagebox.showwarning("Selection Error", "Please select a task.")
            return None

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
            
            # Handle different JSON structures
            if isinstance(data, list):
                # List of task objects
                for item in data:
                    if isinstance(item, dict) and "task" in item:
                        # Ensure all required fields are present
                        task_data = {
                            "task": item["task"],
                            "done": item.get("done", False),
                            "priority": item.get("priority", "Medium"),
                            "due_date": item.get("due_date", "")
                        }
                        self.task.append(task_data)
            elif isinstance(data, dict):
                # Dictionary with tasks as keys and status as values (old format)
                for task_name, status in data.items():
                    if isinstance(status, str) and status.lower() in ["done", "pending"]:
                        done = status.lower() == "done"
                    else:
                        done = False
                    self.task.append({"task": task_name, "done": done, "priority": "Medium", "due_date": ""})
            else:
                raise ValueError("Expected a JSON array or object with tasks.")
                
        except (json.JSONDecodeError, UnicodeDecodeError, OSError, ValueError) as error:
            messagebox.showerror("Import Error", f"Could not import tasks: {error}")
            return

        self.refresh_listbox()

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()


    

    


        




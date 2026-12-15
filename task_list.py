# Persistant Task List
#By Joseph Hinson

import tkinter as tk
from tkinter import messagebox
import os
import json


class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Joey's Task Checker")
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        self.task = []
        self.setup_ui()

    def setup_ui(self):
        title_label = tk.Label(self.root, text="Joey's Task Checker", font=("Helvetica", 16, "bold"), bg="#f0f0f0")
        title_label.pack(pady=10)

        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10)

        self.task_entry = tk.Entry(input_frame, width=40, font=("Helvetica", 12))
        self.task_entry.pack(side=tk.LEFT, padx=5)

        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task, bg="#4CAF50", fg="white", font=("Helvetica", 12))
        add_button.pack(side=tk.LEFT, padx=5)

        list_frame = tk.Frame(self.root, bg="#f0f0f0")
        list_frame.pack(pady=10)

        self.task_listbox = tk.Listbox(list_frame, width=50, height=15, font=("Helvetica", 12))
        self.task_listbox.pack(side=tk.LEFT, padx=5)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        self.info_label = tk.Label(self.root, text="No tasks added yet.", font=("Helvetica", 12), bg="#f0f0f0")
        self.info_label.pack(pady=10)

        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=10)

        delete_button = tk.Button(button_frame, text="Delete Task", command=self.delete_task, bg="#f44336", fg="white", font=("Helvetica", 12))
        delete_button.pack(side=tk.LEFT, padx=5)

        mark_as_done_button = tk.Button(button_frame, text="Mark as Done", command=self.mark_done, bg="#2196F3", fg="white", font=("Helvetica", 12))
        mark_as_done_button.pack(side=tk.LEFT, padx=5)

        import_from_json = tk.Button(button_frame, text="Import from JSON", command=self.import_from_json, bg="#FF9800", fg="white", font=("Helvetica", 12))
        import_from_json.pack(side=tk.LEFT, padx=5)


    def refresh_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for index, task in enumerate(self.task, start=1):
            status = "Done" if task["done"] else "Pending"
            display_text = f"{index}. {task['task']} - {status}"
            self.task_listbox.insert(tk.END, display_text)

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
        file_path = "C:\\Users\\JosephHinson\\OneDrive - OMTAC Defense Solutions\\Desktop\\Projects\\python\\Task_Project\\tasks.json"
        if not os.path.exists(file_path):
            messagebox.showerror("File Not Found", f"The file '{file_path}' does not exist.")
            return
        try:
            with open(file_path, "r") as file:
                data = json.load(file)
                for task, due_date in data.items():
                    self.task.append({"task": f"{task} (Due: {due_date})", "done": False})
                self.refresh_listbox()
        except json.JSONDecodeError:
            messagebox.showerror("JSON Error", "Failed to decode JSON from the file.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()


    

    


        




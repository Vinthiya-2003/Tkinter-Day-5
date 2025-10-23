import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog
import json

class PersonalOrganizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Organizer")
        self.root.geometry("800x500")

        # --- Data storage ---
        self.tasks = []
        self.notes_text = ""

        # --- Layout using PanedWindow ---
        paned = tk.PanedWindow(root, orient=tk.HORIZONTAL, sashrelief=tk.RAISED)
        paned.pack(fill=tk.BOTH, expand=True)

        # Left Frame - Notes Section
        frame_notes = tk.Frame(paned, bg="#f5f5f5")
        paned.add(frame_notes, width=400)
        tk.Label(frame_notes, text="📝 Notes", font=("Arial", 14, "bold"), bg="#f5f5f5").pack(pady=5)
        self.notes_area = tk.Text(frame_notes, wrap=tk.WORD, font=("Arial", 11))
        self.notes_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Right Frame - To-Do List
        frame_tasks = tk.Frame(paned, bg="#eef7fa")
        paned.add(frame_tasks)
        tk.Label(frame_tasks, text="✅ To-Do List", font=("Arial", 14, "bold"), bg="#eef7fa").pack(pady=5)
        self.task_listbox = tk.Listbox(frame_tasks, font=("Arial", 11))
        self.task_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.task_listbox.bind("<Double-Button-1>", self.mark_task_complete)

        # --- Toolbar ---
        toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        tk.Button(toolbar, text="➕ Add Task", command=self.add_task, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5, pady=3)
        tk.Button(toolbar, text="🗑 Delete Task", command=self.delete_task, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5, pady=3)
        tk.Button(toolbar, text="💾 Save All", command=self.save_data, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5, pady=3)
        tk.Button(toolbar, text="📂 Load All", command=self.load_data, bg="#9C27B0", fg="white").pack(side=tk.LEFT, padx=5, pady=3)

        # --- Menu Bar ---
        menubar = tk.Menu(root)
        root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Save", command=self.save_data)
        file_menu.add_command(label="Load", command=self.load_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=root.quit)

        task_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tasks", menu=task_menu)
        task_menu.add_command(label="Add Task", command=self.add_task)
        task_menu.add_command(label="Delete Task", command=self.delete_task)

        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=lambda: messagebox.showinfo("About", "Personal Organizer v1.0\nCreated with Tkinter"))

    # --- Task Management ---
    def add_task(self):
        task = simpledialog.askstring("Add Task", "Enter new task:")
        if task:
            self.task_listbox.insert(tk.END, task)
            self.tasks.append(task)

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected task?")
        if confirm:
            index = selected[0]
            self.task_listbox.delete(index)
            del self.tasks[index]

    def mark_task_complete(self, event):
        index = self.task_listbox.curselection()
        if not index:
            return
        task = self.task_listbox.get(index)
        messagebox.showinfo("Task Completed", f"✅ '{task}' marked as complete!")
        self.task_listbox.delete(index)
        del self.tasks[index]

    # --- Save and Load Functions ---
    def save_data(self):
        data = {
            "notes": self.notes_area.get("1.0", tk.END),
            "tasks": list(self.task_listbox.get(0, tk.END))
        }
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")])
        if file_path:
            with open(file_path, "w") as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Saved", "Data saved successfully!")

    def load_data(self):
        file_path = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")])
        if file_path:
            with open(file_path, "r") as f:
                data = json.load(f)
            self.notes_area.delete("1.0", tk.END)
            self.notes_area.insert(tk.END, data.get("notes", ""))
            self.task_listbox.delete(0, tk.END)
            for task in data.get("tasks", []):
                self.task_listbox.insert(tk.END, task)
            messagebox.showinfo("Loaded", "Data loaded successfully!")

# --- Main Application Run ---
if __name__ == "__main__":
    root = tk.Tk()
    app = PersonalOrganizer(root)
    root.mainloop()

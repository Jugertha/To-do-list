import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

class TodoListApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List App")
        self.root.geometry("500x500")
        self.root.configure(bg='#f0f0f0')
        
        # Data file to store tasks
        self.data_file = "todo_list.json"
        self.tasks = self.load_tasks()
        
        # Create GUI
        self.create_widgets()
        self.update_task_list()

    def create_widgets(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="My Todo List", 
                              font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#333333')
        title_label.pack(pady=(0, 20))
        
        # Input frame
        input_frame = tk.Frame(main_frame, bg='#f0f0f0')
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.task_entry = tk.Entry(input_frame, font=("Arial", 12), width=30)
        self.task_entry.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        self.task_entry.bind("<Return>", lambda event: self.add_task())
        
        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task,
                              bg='#4CAF50', fg='white', font=("Arial", 10, "bold"))
        add_button.pack(side=tk.RIGHT)
        
        # Task list frame
        list_frame = tk.Frame(main_frame, bg='#f0f0f0')
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox for tasks
        self.task_listbox = tk.Listbox(list_frame, font=("Arial", 12), 
                                      yscrollcommand=scrollbar.set,
                                      selectbackground='#e0e0e0',
                                      selectmode=tk.SINGLE)
        self.task_listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        # Bind double-click to edit
        self.task_listbox.bind("<Double-Button-1>", self.edit_task)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        # Action buttons
        complete_button = tk.Button(button_frame, text="Mark Complete", 
                                   command=self.mark_complete, bg='#2196F3', fg='white')
        complete_button.pack(side=tk.LEFT, padx=(0, 10))
        
        edit_button = tk.Button(button_frame, text="Edit Task", 
                               command=self.edit_task, bg='#FF9800', fg='white')
        edit_button.pack(side=tk.LEFT, padx=(0, 10))
        
        delete_button = tk.Button(button_frame, text="Delete Task", 
                                 command=self.delete_task, bg='#f44336', fg='white')
        delete_button.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_button = tk.Button(button_frame, text="Clear All", 
                                command=self.clear_all, bg='#9E9E9E', fg='white')
        clear_button.pack(side=tk.LEFT)

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            self.tasks.append({"text": task_text, "completed": False})
            self.task_entry.delete(0, tk.END)
            self.update_task_list()
            self.save_tasks()
        else:
            messagebox.showwarning("Warning", "Please enter a task!")

    def edit_task(self, event=None):
        selected_index = self.task_listbox.curselection()
        if selected_index:
            index = selected_index[0]
            old_text = self.tasks[index]["text"]
            
            new_text = simpledialog.askstring("Edit Task", "Edit your task:", 
                                             initialvalue=old_text)
            if new_text and new_text.strip():
                self.tasks[index]["text"] = new_text.strip()
                self.update_task_list()
                self.save_tasks()

    def delete_task(self):
        selected_index = self.task_listbox.curselection()
        if selected_index:
            index = selected_index[0]
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
                del self.tasks[index]
                self.update_task_list()
                self.save_tasks()

    def mark_complete(self):
        selected_index = self.task_listbox.curselection()
        if selected_index:
            index = selected_index[0]
            self.tasks[index]["completed"] = not self.tasks[index]["completed"]
            self.update_task_list()
            self.save_tasks()

    def clear_all(self):
        if messagebox.askyesno("Confirm Clear", "Are you sure you want to clear all tasks?"):
            self.tasks = []
            self.update_task_list()
            self.save_tasks()

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            text = task["text"]
            if task["completed"]:
                text = f"✓ {text}"
                self.task_listbox.insert(tk.END, text)
                self.task_listbox.itemconfig(tk.END, {'fg': 'gray'})
            else:
                self.task_listbox.insert(tk.END, text)
                self.task_listbox.itemconfig(tk.END, {'fg': 'black'})

    def load_tasks(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_tasks(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.tasks, f)

def main():
    root = tk.Tk()
    app = TodoListApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
import tkinter as tk
from tkinter import messagebox
from database import Database

# Initialize database
db = Database("notepad.db")

class TextEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Text Editor")
        self.root.geometry("800x600")
        
        # Color Palette
        self.bg_color = "#f0f0f0"
        self.root.configure(bg=self.bg_color)
        
        # Variables
        self.title_var = tk.StringVar()
        self.selected_record_id = None
        self.records = []

        # --- GUI Layout ---
        
        # Main Frame
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left Side: List of Records
        left_frame = tk.Frame(main_frame, bg=self.bg_color)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        tk.Label(left_frame, text="Saved Records", font=("Arial", 12, "bold"), bg=self.bg_color).pack(pady=(0, 5))

        self.listbox = tk.Listbox(left_frame, width=30, height=25, font=("Arial", 10))
        self.listbox.pack(side=tk.LEFT, fill=tk.Y)
        self.listbox.bind('<<ListboxSelect>>', self.select_record)

        scrollbar = tk.Scrollbar(left_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)

        # Right Side: Editor
        right_frame = tk.Frame(main_frame, bg=self.bg_color)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Title Input
        tk.Label(right_frame, text="Title:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(anchor=tk.W)
        self.entry_title = tk.Entry(right_frame, textvariable=self.title_var, font=("Arial", 12))
        self.entry_title.pack(fill=tk.X, pady=(0, 10))

        # Content Input
        tk.Label(right_frame, text="Content:", font=("Arial", 10, "bold"), bg=self.bg_color).pack(anchor=tk.W)
        self.text_content = tk.Text(right_frame, height=20, font=("Arial", 12))
        self.text_content.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Buttons Frame
        btn_frame = tk.Frame(right_frame, bg=self.bg_color)
        btn_frame.pack(fill=tk.X)

        tk.Button(btn_frame, text="Add Record", command=self.add_record, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Update Record", command=self.update_record, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Record", command=self.delete_record, bg="#f44336", fg="white", font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_fields, bg="#FF9800", fg="white", font=("Arial", 10, "bold"), width=12).pack(side=tk.RIGHT, padx=5)

        # Populate List
        self.populate_list()

    def populate_list(self):
        self.listbox.delete(0, tk.END)
        self.records = db.fetch_all()
        for row in self.records:
            self.listbox.insert(tk.END, row[1]) # Display Title

    def select_record(self, event):
        try:
            index = self.listbox.curselection()[0]
            selected_row = self.records[index]
            
            self.selected_record_id = selected_row[0] # ID
            
            # Update Fields
            self.entry_title.delete(0, tk.END)
            self.entry_title.insert(tk.END, selected_row[1]) # Title
            
            self.text_content.delete("1.0", tk.END)
            self.text_content.insert(tk.END, selected_row[2]) # Content
        except IndexError:
            pass

    def add_record(self):
        title = self.title_var.get()
        content = self.text_content.get("1.0", tk.END).strip()
        
        if not title or not content:
            messagebox.showwarning("Input Error", "Please verify that both Title and Content fields are filled.")
            return

        db.insert(title, content)
        self.populate_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Record Added Successfully")

    def update_record(self):
        if self.selected_record_id is None:
            messagebox.showwarning("Selection Error", "Please select a record to update.")
            return

        title = self.title_var.get()
        content = self.text_content.get("1.0", tk.END).strip()
        
        if not title or not content:
            messagebox.showwarning("Input Error", "Please verify that both Title and Content fields are filled.")
            return

        db.update(self.selected_record_id, title, content)
        self.populate_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Record Updated Successfully")

    def delete_record(self):
        if self.selected_record_id is None:
            messagebox.showwarning("Selection Error", "Please select a record to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?")
        if confirm:
            db.remove(self.selected_record_id)
            self.populate_list()
            self.clear_fields()
            messagebox.showinfo("Success", "Record Deleted Successfully")

    def clear_fields(self):
        self.title_var.set("")
        self.text_content.delete("1.0", tk.END)
        self.selected_record_id = None
        self.listbox.selection_clear(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = TextEditorApp(root)
    root.mainloop()

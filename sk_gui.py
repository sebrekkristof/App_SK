import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from sk_database import SKDatabaseManager
from typing import Optional

class SKNoteApp:
    def __init__(self, root):
        self.root = root
        self.db_manager = SKDatabaseManager()
        self.current_note_id = None
        
        self.setup_window()
        self.create_widgets()
        self.setup_styles()
        self.bind_events()
        self.refresh_notes()
    
    def setup_window(self):
        self.root.title("Note-Taking App")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")
        self.root.minsize(800, 600)
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Title.TLabel', 
                       font=('Arial', 16, 'bold'),
                       background="#f0f0f0",
                       foreground="#2c3e50")
        
        style.configure('Header.TLabel',
                       font=('Arial', 12, 'bold'),
                       background="#f0f0f0",
                       foreground="#34495e")
        
        style.configure('Custom.TButton',
                       font=('Arial', 10, 'bold'),
                       padding=10)
        
        style.configure('Search.TEntry',
                       font=('Arial', 11),
                       fieldbackground="#ffffff")
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title_label = ttk.Label(main_frame, text="📝 Note-Taking Application", style='Title.TLabel')
        title_label.pack(pady=(0, 20))
        
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        left_frame = ttk.Frame(content_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        search_frame = ttk.Frame(left_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="🔍 Search:", style='Header.TLabel').pack(side=tk.LEFT, padx=(0, 10))
        
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, style='Search.TEntry')
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        notes_label = ttk.Label(left_frame, text="📚 Notes List", style='Header.TLabel')
        notes_label.pack(pady=(10, 5), anchor=tk.W)
        
        tree_frame = ttk.Frame(left_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        columns = ('ID', 'Title', 'Tags', 'Created')
        self.notes_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        self.notes_tree.heading('ID', text='ID')
        self.notes_tree.heading('Title', text='Title')
        self.notes_tree.heading('Tags', text='Tags')
        self.notes_tree.heading('Created', text='Created')
        
        self.notes_tree.column('ID', width=50, minwidth=40)
        self.notes_tree.column('Title', width=200, minwidth=150)
        self.notes_tree.column('Tags', width=150, minwidth=100)
        self.notes_tree.column('Created', width=150, minwidth=120)
        
        scrollbar_tree = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.notes_tree.yview)
        self.notes_tree.configure(yscrollcommand=scrollbar_tree.set)
        
        self.notes_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_tree.pack(side=tk.RIGHT, fill=tk.Y)
        
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        editor_label = ttk.Label(right_frame, text="✏️ Note Editor", style='Header.TLabel')
        editor_label.pack(pady=(0, 10), anchor=tk.W)
        
        form_frame = ttk.Frame(right_frame)
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(form_frame, text="Title:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.title_entry = ttk.Entry(form_frame, font=('Arial', 11))
        self.title_entry.grid(row=0, column=1, sticky=tk.EW, padx=(10, 0), pady=5)
        
        ttk.Label(form_frame, text="Tags:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.tags_entry = ttk.Entry(form_frame, font=('Arial', 11))
        self.tags_entry.grid(row=1, column=1, sticky=tk.EW, padx=(10, 0), pady=5)
        
        form_frame.columnconfigure(1, weight=1)
        
        ttk.Label(right_frame, text="Content:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(10, 5))
        
        self.content_text = scrolledtext.ScrolledText(
            right_frame,
            wrap=tk.WORD,
            font=('Arial', 11),
            height=20,
            bg="#ffffff",
            fg="#2c3e50"
        )
        self.content_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        button_frame = ttk.Frame(right_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.add_button = ttk.Button(button_frame, text="➕ Add Note", style='Custom.TButton')
        self.add_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.update_button = ttk.Button(button_frame, text="✏️ Update Note", style='Custom.TButton')
        self.update_button.pack(side=tk.LEFT, padx=5)
        
        self.delete_button = ttk.Button(button_frame, text="🗑️ Delete Note", style='Custom.TButton')
        self.delete_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(button_frame, text="🔄 Clear Form", style='Custom.TButton')
        self.clear_button.pack(side=tk.LEFT, padx=(5, 0))
    
    def bind_events(self):
        self.add_button.configure(command=self.SK_add_note)
        self.update_button.configure(command=self.SK_update_note)
        self.delete_button.configure(command=self.SK_delete_note)
        self.clear_button.configure(command=self.SK_clear_form)
        
        self.notes_tree.bind('<<TreeviewSelect>>', self.SK_on_note_select)
        self.search_var.trace('w', self.SK_on_search)
    
    def SK_add_note(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        tags = self.tags_entry.get().strip()
        
        if not title or not content:
            messagebox.showwarning("Warning", "Title and content are required!")
            return
        
        if self.db_manager.SK_add_note(title, content, tags):
            messagebox.showinfo("Success", "Note added successfully!")
            self.SK_clear_form()
            self.refresh_notes()
        else:
            messagebox.showerror("Error", "Failed to add note!")
    
    def SK_update_note(self):
        if not self.current_note_id:
            messagebox.showwarning("Warning", "Please select a note to update!")
            return
        
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        tags = self.tags_entry.get().strip()
        
        if not title or not content:
            messagebox.showwarning("Warning", "Title and content are required!")
            return
        
        if self.db_manager.SK_update_note(self.current_note_id, title, content, tags):
            messagebox.showinfo("Success", "Note updated successfully!")
            self.SK_clear_form()
            self.refresh_notes()
        else:
            messagebox.showerror("Error", "Failed to update note!")
    
    def SK_delete_note(self):
        if not self.current_note_id:
            messagebox.showwarning("Warning", "Please select a note to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this note?"):
            if self.db_manager.SK_delete_note(self.current_note_id):
                messagebox.showinfo("Success", "Note deleted successfully!")
                self.SK_clear_form()
                self.refresh_notes()
            else:
                messagebox.showerror("Error", "Failed to delete note!")
    
    def SK_clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)
        self.tags_entry.delete(0, tk.END)
        self.current_note_id = None
        
        for item in self.notes_tree.selection():
            self.notes_tree.selection_remove(item)
    
    def SK_on_note_select(self, event):
        selection = self.notes_tree.selection()
        if selection:
            item = selection[0]
            values = self.notes_tree.item(item, 'values')
            
            self.current_note_id = int(values[0])
            
            notes = self.db_manager.SK_get_all_notes()
            for note in notes:
                if note[0] == self.current_note_id:
                    self.title_entry.delete(0, tk.END)
                    self.title_entry.insert(0, note[1])
                    
                    self.content_text.delete("1.0", tk.END)
                    self.content_text.insert("1.0", note[2])
                    
                    self.tags_entry.delete(0, tk.END)
                    self.tags_entry.insert(0, note[3])
                    break
    
    def SK_on_search(self, *args):
        query = self.search_var.get().strip()
        if query:
            notes = self.db_manager.SK_search_notes(query)
        else:
            notes = self.db_manager.SK_get_all_notes()
        
        self.populate_tree(notes)
    
    def refresh_notes(self):
        notes = self.db_manager.SK_get_all_notes()
        self.populate_tree(notes)
    
    def populate_tree(self, notes):
        for item in self.notes_tree.get_children():
            self.notes_tree.delete(item)
        
        for note in notes:
            note_id, title, content, tags, created = note
            created_short = created.split()[0] if created else ""
            content_preview = (content[:30] + "...") if len(content) > 30 else content
            
            self.notes_tree.insert('', 'end', values=(note_id, title, tags, created_short))

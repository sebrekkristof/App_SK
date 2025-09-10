import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
from sk_database import SKDatabaseManager
from sk_gui import SKNoteApp

def main():
    root = tk.Tk()
    app = SKNoteApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

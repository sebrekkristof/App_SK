import sqlite3
from datetime import datetime
from typing import List, Tuple, Optional

class SKDatabaseManager:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    tags TEXT DEFAULT '',
                    created_date TEXT NOT NULL
                )
            ''')
            conn.commit()
    
    def SK_add_note(self, title: str, content: str, tags: str = '') -> bool:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cursor.execute(
                    'INSERT INTO notes (title, content, tags, created_date) VALUES (?, ?, ?, ?)',
                    (title, content, tags, created_date)
                )
                conn.commit()
                return True
        except sqlite3.Error:
            return False
    
    def SK_get_all_notes(self) -> List[Tuple]:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT id, title, content, tags, created_date FROM notes ORDER BY created_date DESC')
                return cursor.fetchall()
        except sqlite3.Error:
            return []
    
    def SK_search_notes(self, query: str) -> List[Tuple]:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                search_pattern = f'%{query}%'
                cursor.execute('''
                    SELECT id, title, content, tags, created_date FROM notes 
                    WHERE title LIKE ? OR content LIKE ? OR tags LIKE ?
                    ORDER BY created_date DESC
                ''', (search_pattern, search_pattern, search_pattern))
                return cursor.fetchall()
        except sqlite3.Error:
            return []
    
    def SK_delete_note(self, note_id: int) -> bool:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    def SK_update_note(self, note_id: int, title: str, content: str, tags: str = '') -> bool:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'UPDATE notes SET title = ?, content = ?, tags = ? WHERE id = ?',
                    (title, content, tags, note_id)
                )
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False

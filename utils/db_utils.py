import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'taskflow.db')

class DatabaseConnection:
    
    @staticmethod
    def get_connection():
        try:
            conn = sqlite3.connect(DATABASE_PATH)
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            raise e

    @staticmethod
    def execute_query(query, params=(), commit=False):
        conn = DatabaseConnection.get_connection()
        cursor = conn.cursor()
        result = None
        
        try:
            cursor.execute(query, params)
            if commit:
                conn.commit()
                result = cursor.lastrowid if query.strip().upper().startswith("INSERT") else cursor.rowcount
            else:
                result = cursor.fetchall()
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Database query execution error: {e}")
            raise e
        finally:
            cursor.close()
            conn.close()
            
        return result
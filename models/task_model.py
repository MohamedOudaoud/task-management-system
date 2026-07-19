from utils.db_utils import DatabaseConnection

class TaskModel:
    """
    Handles all database CRUD operations related to the Task entity.
    """
    
    @staticmethod
    def create_task(title, description, priority, status, category, due_date, user_id):
        """
        Inserts a new task associated with a specific user.
        """
        query = """
            INSERT INTO tasks (title, description, priority, status, category, due_date, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?);
        """
        params = (title, description, priority, status, category, due_date, user_id)
        return DatabaseConnection.execute_query(query, params, commit=True)

    @staticmethod
    def get_user_tasks(user_id):
        """
        Retrieves all tasks belonging to a specific user.
        """
        query = "SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC;"
        return DatabaseConnection.execute_query(query, (user_id,))

    @staticmethod
    def update_task(task_id, user_id, title, description, priority, status, category, due_date):
        """
        Updates an existing task's properties. Checks user_id for security.
        """
        query = """
            UPDATE tasks 
            SET title = ?, description = ?, priority = ?, status = ?, category = ?, due_date = ?
            WHERE id = ? AND user_id = ?;
        """
        params = (title, description, priority, status, category, due_date, task_id, user_id)
        return DatabaseConnection.execute_query(query, params, commit=True)

    @staticmethod
    def delete_task(task_id, user_id):
        """
        Deletes a specific task after confirming it belongs to the active user.
        """
        query = "DELETE FROM tasks WHERE id = ? AND user_id = ?;"
        return DatabaseConnection.execute_query(query, (task_id, user_id), commit=True)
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
    
    @staticmethod
    def get_task_counts(user_id):
        """
        Fetches summary analytics counters for the dashboard cards.
        """
        query = """
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END) as completed,
                SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) as pending
            FROM tasks WHERE user_id = ?;
        """
        results = DatabaseConnection.execute_query(query, (user_id,))
        # Default to zeroes if no records exist yet
        if results and results[0]['total'] > 0:
            return results[0]
        return {'total': 0, 'completed': 0, 'pending': 0}

    @staticmethod
    def filter_and_search_tasks(user_id, search_term=None, status_filter=None, priority_filter=None):
        """
        Dynamically constructs a SQL query to filter and search a user's tasks.
        """
        # Base query
        query = "SELECT * FROM tasks WHERE user_id = ?"
        params = [user_id]

        # Dynamically append search criteria
        if search_term:
            query += " AND title LIKE ?"
            params.append(f"%{search_term}%")
            
        if status_filter:
            query += " AND status = ?"
            params.append(status_filter)
            
        if priority_filter:
            query += " AND priority = ?"
            params.append(priority_filter)

        # Sort by creation date
        query += " ORDER BY created_at DESC;"
        
        return DatabaseConnection.execute_query(query, tuple(params))
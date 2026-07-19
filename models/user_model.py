from utils.db_utils import DatabaseConnection

class UserModel:
    """
    Handles all database operations related to the User entity.
    """
    
    @staticmethod
    def create_user(username, email, password_hash):
        """
        Inserts a new user into the database.
        Returns the new user's ID if successful, or None if the email already exists.
        """
        query = """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?);
        """
        try:
            # Executes the query and returns the last inserted row ID
            user_id = DatabaseConnection.execute_query(query, (username, email, password_hash), commit=True)
            return user_id
        except Exception:
            # Typically triggers if the email uniqueness constraint is violated
            return None

    @staticmethod
    def find_by_email(email):
        """
        Retrieves a user record by their unique email.
        Returns a dictionary-like row or None if not found.
        """
        query = "SELECT * FROM users WHERE email = ?;"
        results = DatabaseConnection.execute_query(query, (email,))
        return results[0] if results else None

    @staticmethod
    def find_by_id(user_id):
        """
        Retrieves a user record by their primary key ID.
        """
        query = "SELECT * FROM users WHERE id = ?;"
        results = DatabaseConnection.execute_query(query, (user_id,))
        return results[0] if results else None
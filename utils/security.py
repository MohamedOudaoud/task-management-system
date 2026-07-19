from werkzeug.security import generate_password_hash, check_password_hash

class SecurityUtils:
    """
    Utility class to handle secure password operations.
    """

    @staticmethod
    def hash_password(password):
        """
        Takes a plain text password and returns a secure, encrypted hash string.
        """
        return generate_password_hash(password)

    @staticmethod
    def verify_password(plain_password, hashed_password):
        """
        Compares a plain text password with a stored hash.
        Returns True if they match, False otherwise.
        """
        return check_password_hash(hashed_password, plain_password)
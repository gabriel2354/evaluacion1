from db_singleton import Database
from strategies import PasswordPolicy

class UserService:
    def __init__(self, policy: PasswordPolicy):
        self.db = Database()
        self.policy = policy

    def set_policy(self, policy: PasswordPolicy):
        self.policy = policy

    def register(self, username: str, email: str, password: str) -> bool:
        if not self.policy.validate(password):
            raise ValueError("La contraseña no cumple la política actual")
        self.db.insert_user(username, email, password)
        return True

    def authenticate_username(self, username: str, password: str) -> bool:
        u = self.db.get_user_by_username(username)
        return bool(u and u["password"] == password)

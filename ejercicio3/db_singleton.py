from typing import Optional, Dict, Any

class Database:
    _instance: Optional["Database"] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.users: Dict[str, Dict[str, Any]] = {}  # username -> {email, password}
        return cls._instance

    def insert_user(self, username: str, email: str, password: str):
        if username in self.users:
            raise ValueError("El usuario ya existe")
        self.users[username] = {"email": email, "password": password}

    def get_user_by_username(self, username: str):
        return self.users.get(username)

    def get_user_by_email(self, email: str):
        for u, data in self.users.items():
            if data["email"] == email:
                return {"username": u, **data}
        return None

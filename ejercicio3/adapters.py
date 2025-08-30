from abc import ABC, abstractmethod
from user_service import UserService
from db_singleton import Database

class Authenticator(ABC):
    @abstractmethod
    def authenticate(self, identifier: str, password: str) -> bool: ...

class UsernameAuthAdapter(Authenticator):
    def __init__(self, service: UserService):
        self.service = service

    def authenticate(self, username: str, password: str) -> bool:
        return self.service.authenticate_username(username, password)

class EmailAuthAdapter(Authenticator):
    def __init__(self, service: UserService):
        self.service = service
        self.db = Database()

    def authenticate(self, email: str, password: str) -> bool:
        user = self.db.get_user_by_email(email)
        if not user:
            return False
        return self.service.authenticate_username(user["username"], password)

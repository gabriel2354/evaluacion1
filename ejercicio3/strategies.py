import re
from abc import ABC, abstractmethod

class PasswordPolicy(ABC):
    @abstractmethod
    def validate(self, password: str) -> bool: ...

class WeakPolicy(PasswordPolicy):
    def validate(self, p: str) -> bool:
        return len(p) >= 4

class MediumPolicy(PasswordPolicy):
    def validate(self, p: str) -> bool:
        return len(p) >= 6 and re.search(r"[A-Za-z]", p) and re.search(r"\d", p)

class StrongPolicy(PasswordPolicy):
    def validate(self, p: str) -> bool:
        return (len(p) >= 8 and re.search(r"[a-z]", p) and re.search(r"[A-Z]", p)
                and re.search(r"\d", p) and re.search(r"[^A-Za-z0-9]", p))

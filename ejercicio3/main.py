from strategies import StrongPolicy, MediumPolicy
from user_service import UserService
from adapters import UsernameAuthAdapter, EmailAuthAdapter

if __name__ == "__main__":
    # Política fuerte para el primer registro
    service = UserService(StrongPolicy())
    service.register("gab", "gab@example.com", "A1!abcde")   # OK (fuerte)

    # Cambiamos a política media para otro usuario
    service.set_policy(MediumPolicy())
    service.register("nina", "nina@mail.com", "abc123")      # OK (media)

    # Autenticadores (adapters)
    user_auth = UsernameAuthAdapter(service)
    email_auth = EmailAuthAdapter(service)

    print("Login por usuario (OK):", user_auth.authenticate("gab", "A1!abcde"))
    print("Login por usuario (FAIL):", user_auth.authenticate("gab", "wrong"))
    print("Login por email (OK):   ", email_auth.authenticate("nina@mail.com", "abc123"))
    print("Login por email (FAIL): ", email_auth.authenticate("nina@mail.com", "bad"))

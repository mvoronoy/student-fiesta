#
#   Fix violation of Single Responsibility Principle (SRP)
#
# Було: User відповідав за дані, збереження в БД, email і звіти.
# Стало: User лише зберігає дані, кожна інша відповідальність у власному класі.


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class UserRepository:
    """Відповідає тільки за збереження користувача."""

    def save(self, user: User):
        print(f"Saving {user.name} to database")


class EmailService:
    """Відповідає тільки за надсилання листів."""

    def send(self, user: User, message: str):
        print(f"Sending email to {user.email}: {message}")


class UserReportGenerator:
    """Відповідає тільки за формування звіту."""

    def generate(self, user: User):
        print(f"Generating report for {user.name}")


if __name__ == "__main__":
    user = User("Alice", "alice@example.com")
    UserRepository().save(user)
    EmailService().send(user, "Welcome!")
    UserReportGenerator().generate(user)

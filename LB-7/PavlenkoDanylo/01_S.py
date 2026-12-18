#   Кожен клас має лише одну відповідальність.
class User:
    """Тільки дані користувача."""
    def __init__(self, name, email):
        self.name = name
        self.email = email


class UserRepository:
    """Тільки збереження в базу даних."""
    def save(self, user):
        print(f"Saving {user.name} to database")


class EmailService:
    """Тільки надсилання листів."""
    def send(self, user, message):
        print(f"Sending email to {user.email}: {message}")


class ReportGenerator:
    """Тільки створення звітів."""
    def generate(self, user):
        print(f"Generating report for {user.name}")


user = User("Danylo", "danylo@example.com")
UserRepository().save(user)
EmailService().send(user, "Hello!")
ReportGenerator().generate(user)
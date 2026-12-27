class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class UserRepository:
    def save(self, user):
        print(f"Saving {user.name} to database")


class EmailService:
    def send(self, user, message):
        print(f"Sending email to {user.email}: {message}")


class ReportGenerator:
    def generate(self, user):
        print(f"Generating report for {user.name}")


user = User("Alice", "alice@mail.com")
UserRepository().save(user)
EmailService().send(user, "Welcome!")
ReportGenerator().generate(user)
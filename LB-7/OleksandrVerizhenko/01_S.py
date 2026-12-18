class User:
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email


class UserRepository:
    def save(self, user: User) -> None:
        print(f"Saving {user.name} to database")


class EmailService:
    def send_email(self, user: User, message: str) -> None:
        print(f"Sending email to {user.email}: {message}")


class UserReportGenerator:
    def generate(self, user: User) -> str:
        report = f"Report for {user.name} ({user.email})"
        print(f"Generating report for {user.name}")
        return report


if __name__ == "__main__":
    user = User("Alice", "alice@example.com")
    UserRepository().save(user)
    EmailService().send_email(user, "Welcome!")
    UserReportGenerator().generate(user)
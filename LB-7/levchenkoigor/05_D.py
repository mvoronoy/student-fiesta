#
#  Fix violation of Dependency Inversion Principle (DIP)
# High-level modules should not depend on low-level modules. Both should depend on abstractions.
#
# Було: UserService сам створював MySQLDatabase.
# Стало: UserService залежить від абстракції Database, яку отримує через конструктор.

from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def save(self, data):
        pass


class MySQLDatabase(Database):
    def connect(self):
        print("Connecting to MySQL")

    def save(self, data):
        print(f"Saving to MySQL: {data}")


class PostgreSQLDatabase(Database):
    def connect(self):
        print("Connecting to PostgreSQL")

    def save(self, data):
        print(f"Saving to PostgreSQL: {data}")


class UserService:
    def __init__(self, database: Database):
        self.database = database

    def register_user(self, name):
        self.database.connect()
        self.database.save(name)


if __name__ == "__main__":
    UserService(MySQLDatabase()).register_user("Alice")
    UserService(PostgreSQLDatabase()).register_user("Bob")
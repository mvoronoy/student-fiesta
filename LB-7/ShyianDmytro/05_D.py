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


class PostgresDatabase(Database):
    def connect(self):
        print("Connecting to PostgreSQL")

    def save(self, data):
        print(f"Saving to PostgreSQL: {data}")


class UserService:
    def __init__(self, database):
        self.database = database

    def register_user(self, name):
        self.database.connect()
        self.database.save(name)


UserService(MySQLDatabase()).register_user("Alice")
UserService(PostgresDatabase()).register_user("Bob")
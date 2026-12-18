
from dataclasses import dataclass
from pathlib import Path


# Незмінний опис емодзі
@dataclass(frozen=True)
class Emoji:
    symbol_id: str
    symbol: str

    def draw(self):
        print(self.symbol)


# Сховище емодзі
class EmojiDatabase:
    def __init__(self, filename):
        self.filename = Path(filename)

    def get_description(self, symbol_id):
        with self.filename.open("r", encoding="utf-8") as file:
            for line in file:
                if "|" not in line:
                    continue

                identifier, symbol = line.strip().split("|", 1)

                if identifier == symbol_id:
                    return symbol

        raise KeyError(symbol_id)


# Фабрика, яка повторно використовує створені об'єкти
class EmojiFactory:
    def __init__(self, database):
        self.database = database
        self.emojis = {}

    def get_emoji(self, symbol_id):
        if symbol_id not in self.emojis:
            symbol = self.database.get_description(symbol_id)
            self.emojis[symbol_id] = Emoji(symbol_id, symbol)

        return self.emojis[symbol_id]


# Клієнт програми
class Client:
    def __init__(self, factory):
        self.factory = factory

    def draw(self, symbol_id):
        try:
            emoji = self.factory.get_emoji(symbol_id)
            emoji.draw()
        except KeyError:
            print("Емодзі не знайдено")


def main():
    database = EmojiDatabase(
        Path(__file__).resolve().with_name("emoji.db")
    )

    factory = EmojiFactory(database)
    client = Client(factory)

    print("Введіть ідентифікатор емодзі або exit для виходу")

    while True:
        command = input("> ").strip()

        if command.lower() == "exit":
            break

        # Підтримка команд draw symbol-A та symbol-A
        parts = command.split()

        if len(parts) == 2 and parts[0] == "draw":
            symbol_id = parts[1]
        elif len(parts) == 1:
            symbol_id = parts[0]
        else:
            print("Невірна команда")
            continue

        client.draw(symbol_id)

    print("Створено об'єктів:", len(factory.emojis))


if __name__ == "__main__":
    main()

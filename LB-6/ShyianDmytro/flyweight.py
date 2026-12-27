class Emoji:
    def __init__(self, emoji_id, symbol):
        self.emoji_id = emoji_id
        self.symbol = symbol
        print(f"[NEW] створено об'єкт для {emoji_id}")

    def draw(self):
        print(f"draw {self.emoji_id} -> {self.symbol}")


class EmojiDatabase:
    def load(self, emoji_id):
        print(f"[DB] шукаю {emoji_id} в emoji.db")
        with open("emoji.db", encoding="utf-8") as f:
            for line in f:
                key, symbol = line.strip().split(";")
                if key == emoji_id:
                    return symbol
        return None


class EmojiFactory:
    def __init__(self):
        self.cache = {}
        self.db = EmojiDatabase()

    def get(self, emoji_id):
        if emoji_id in self.cache:
            print(f"[CACHE] {emoji_id} вже є")
            return self.cache[emoji_id]
        symbol = self.db.load(emoji_id)
        if symbol is None:
            print(f"[ERROR] {emoji_id} немає в сховищі")
            return None
        self.cache[emoji_id] = Emoji(emoji_id, symbol)
        return self.cache[emoji_id]


factory = EmojiFactory()
commands = ["draw symbol-A", "draw symbol-B", "draw symbol-A", "draw symbol-C",
            "draw symbol-B", "draw symbol-A", "draw symbol-X1"]

for command in commands:
    emoji = factory.get(command.split()[1])
    if emoji:
        emoji.draw()

print("Команд:", len(commands))
print("Створено об'єктів:", len(factory.cache))
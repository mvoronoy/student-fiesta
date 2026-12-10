from dataclasses import dataclass


@dataclass(frozen=True)
class Emoji:

    symbol_id: str
    glyph: str
    unicode_code: str

    def draw(self, step: int) -> None:
        print(f"[{step}] {self.symbol_id} -> {self.glyph}  ({self.unicode_code}, об'єкт #{id(self)})")


class EmojiDatabase:
    def __init__(self) -> None:
        self._records: dict[str, tuple[str, str]] = {
            "symbol-A": ("😀", "U+1F600"),
            "symbol-B": ("🚀", "U+1F680"),
            "symbol-C": ("❤️", "U+2764"),
            "symbol-D": ("🔥", "U+1F525"),
            "symbol-E": ("🎉", "U+1F389"),
            "symbol-F": ("🧠", "U+1F9E0"),
            "symbol-G": ("⚡", "U+26A1"),
            "symbol-H": ("🍕", "U+1F355"),
            "symbol-I": ("🐱", "U+1F431"),
            "symbol-J": ("🛠️", "U+1F6E0"),
            "symbol-K": ("🌟", "U+1F31F"),
            "symbol-L": ("☕", "U+2615"),
            "symbol-M": ("💻", "U+1F4BB"),
            "symbol-N": ("🎯", "U+1F3AF"),
            "symbol-O": ("🛡️", "U+1F6E1"),
        }

    def load_emoji(self, symbol_id: str) -> Emoji | None:
        entry = self._records.get(symbol_id)
        if entry is None:
            return None
        glyph, code = entry
        print(f"   [DB] Завантажено '{symbol_id}' зі сховища")
        return Emoji(symbol_id=symbol_id, glyph=glyph, unicode_code=code)
class EmojiFactory:
    def __init__(self, database: EmojiDatabase) -> None:
        self._database = database
        self._cache: dict[str, Emoji] = {}
        self._created_count = 0
        self._reused_count = 0

    def get_emoji(self, symbol_id: str) -> Emoji | None:
        if symbol_id in self._cache:
            self._reused_count += 1
            print(f"   [Factory] Взято з кешу: '{symbol_id}'")
            return self._cache[symbol_id]

        emoji = self._database.load_emoji(symbol_id)
        if emoji is None:
            print(f"   [Factory] Не знайдено '{symbol_id}' у сховищі")
            return None

        self._cache[symbol_id] = emoji
        self._created_count += 1
        print(f"   [Factory] Створено новий Flyweight для '{symbol_id}'")
        return emoji

    def print_stats(self) -> None:
        print("\n=== СТАТИСТИКА ===")
        print(f"Створено унікальних об'єктів: {self._created_count}")
        print(f"Повторних звернень до кешу:   {self._reused_count}")
        print(f"Закешовані ID:                 {list(self._cache.keys())}")
        print("==================")


def run_interactive_client(factory: EmojiFactory) -> None:
    print("Введіть команду (наприклад: draw symbol-A). Для виходу: exit")
    step = 0

    while True:
        try:
            raw_cmd = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not raw_cmd:
            continue

        if raw_cmd.lower() in {"exit", "quit"}:
            break

        if raw_cmd.lower() == "stats":
            factory.print_stats()
            continue

        parts = raw_cmd.split()
        if len(parts) != 2 or parts[0] != "draw":
            print("Невідома команда. Використовуйте формат: draw <symbol-id> (або 'stats', 'exit')")
            continue

        step += 1
        emoji = factory.get_emoji(parts[1])
        if emoji is not None:
            emoji.draw(step)

    factory.print_stats()


if __name__ == "__main__":
    db = EmojiDatabase()
    factory = EmojiFactory(db)
    run_interactive_client(factory)
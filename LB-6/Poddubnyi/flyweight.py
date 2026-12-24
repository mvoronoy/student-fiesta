
from pathlib import Path
from dataclasses import dataclass
import sys


# ==========================================
# DATABASE
# ==========================================

class EmojiStorage:
    """Зберігання та пошук описів емодзі."""

    def __init__(self):
        self.file_path = Path(__file__).parent / "emoji.db"
        self.searches = 0

    def find(self, identifier):
        """Знаходить Unicode-символ за його ідентифікатором."""

        self.searches += 1

        if not self.file_path.is_file():
            raise FileNotFoundError(
                f"Database file not found: {self.file_path}"
            )

        with self.file_path.open("r", encoding="utf-8") as database:
            for record in database:
                record = record.strip()

                if not record or record.startswith("#"):
                    continue

                if "=" not in record:
                    continue

                name, value = record.split("=", 1)

                if name.strip() == identifier:
                    return value.strip()

        return None

    def identifiers(self):
        """Повертає список доступних ідентифікаторів."""

        result = []

        with self.file_path.open("r", encoding="utf-8") as database:
            for record in database:
                record = record.strip()

                if record and not record.startswith("#") and "=" in record:
                    name = record.split("=", 1)[0].strip()
                    result.append(name)

        return result


# ==========================================
# FLYWEIGHT
# ==========================================

@dataclass(frozen=True, slots=True)
class Emoji:
    """Незмінний об'єкт, який представляє одне емодзі."""

    identifier: str
    character: str

    def display(self):
        print(f"{self.identifier} -> {self.character}")


# ==========================================
# FLYWEIGHT FACTORY
# ==========================================

class EmojiPool:
    """Фабрика для створення та повторного використання емодзі."""

    def __init__(self, storage):
        self.storage = storage
        self.objects = {}

        self.new_objects = 0
        self.cache_hits = 0

    def obtain(self, identifier):
        """Отримує об'єкт із кешу або створює новий."""

        # Спочатку шукаємо готовий об'єкт
        if identifier in self.objects:
            self.cache_hits += 1

            print(f"[CACHE] Reusing: {identifier}")

            return self.objects[identifier]

        # Якщо об'єкта немає, звертаємося до сховища
        character = self.storage.find(identifier)

        if character is None:
            print(f"[ERROR] Unknown emoji: {identifier}")
            return None

        # Створюємо новий об'єкт
        item = Emoji(identifier, character)

        # Додаємо його до спільного кешу
        self.objects[identifier] = item

        self.new_objects += 1

        print(f"[FACTORY] Created: {identifier}")

        return item

    def statistics(self):
        """Показує результати роботи фабрики."""

        print("\n" + "=" * 40)
        print("          FLYWEIGHT STATISTICS")
        print("=" * 40)

        print(f"Created objects:       {self.new_objects}")
        print(f"Reused objects:        {self.cache_hits}")
        print(f"Database searches:     {self.storage.searches}")
        print(f"Objects in memory:     {len(self.objects)}")

        print("\nCurrently cached emojis:")

        for identifier, item in self.objects.items():
            print(f"  {identifier:12} {item.character}")

        print("=" * 40)


# ==========================================
# DEMONSTRATION
# ==========================================

def demonstration(factory):
    """Перевірка послідовності запитів із лабораторної."""

    requests = [
        "symbol-A",
        "symbol-B",
        "symbol-A",
        "symbol-C",
        "symbol-B",
        "symbol-A"
    ]

    print("\n========== DEMONSTRATION ==========")

    for identifier in requests:
        print(f"\nRequest: draw {identifier}")

        emoji = factory.obtain(identifier)

        if emoji:
            emoji.display()

    print("\n========== IDENTITY CHECK ==========")

    first = factory.obtain("symbol-A")
    second = factory.obtain("symbol-A")

    if first is second:
        print("SUCCESS: Both references point to the same object.")
    else:
        print("ERROR: Different objects were created.")

    factory.statistics()


# ==========================================
# USER INTERFACE
# ==========================================

def show_menu():
    print("\n" + "=" * 42)
    print("             EMOJI FLYWEIGHT")
    print("=" * 42)

    print("Available commands:")
    print("  draw symbol-A  - display an emoji")
    print("  demo           - run demonstration")
    print("  list           - show all identifiers")
    print("  stats          - show statistics")
    print("  help           - show this menu")
    print("  exit           - close the program")

    print("=" * 42)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    storage = EmojiStorage()
    factory = EmojiPool(storage)

    show_menu()

    while True:
        try:
            command = input("\nCommand > ").strip()

        except (EOFError, KeyboardInterrupt):
            print("\nProgram closed.")
            break

        if not command:
            continue

        parts = command.split(maxsplit=1)
        action = parts[0].lower()

        if action == "exit":
            print("Goodbye!")
            factory.statistics()
            break

        elif action == "help":
            show_menu()

        elif action == "demo":
            demonstration(factory)

        elif action == "stats":
            factory.statistics()

        elif action == "list":
            try:
                print("\nAvailable identifiers:")

                for identifier in storage.identifiers():
                    print(f"  - {identifier}")

            except OSError as error:
                print(f"[ERROR] {error}")

        elif action == "draw":
            if len(parts) != 2 or not parts[1].strip():
                print("[ERROR] Enter an identifier after draw.")
                continue

            identifier = parts[1].strip()

            try:
                emoji = factory.obtain(identifier)

                if emoji is not None:
                    emoji.display()

            except OSError as error:
                print(f"[ERROR] {error}")

        else:
            print("[ERROR] Unknown command. Type 'help'.")


if __name__ == "__main__":
    main()

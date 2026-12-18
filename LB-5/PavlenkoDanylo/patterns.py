import copy
class Singleton(type):
    instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls.instances:
            cls.instances[cls] = super().__call__(*args, **kwargs)
        return cls.instances[cls]
class Crust:
    name = ""
    price = 0
class ClassicCrust(Crust):
    name = "класичні бортики"
    price = 0
class CheeseCrust(Crust):
    name = "сирні бортики"
    price = 30
class Sauce:
    name = ""
    price = 0
class TomatoSauce(Sauce):
    name = "томатний соус"
    price = 10


class CreamSauce(Sauce):
    name = "вершковий соус"
    price = 15


# Abstract Factory + Singleton
class PizzaFactory(metaclass=Singleton):
    def create_crust(self):
        raise NotImplementedError

    def create_sauce(self):
        raise NotImplementedError


class ClassicFactory(PizzaFactory):
    def create_crust(self):
        return ClassicCrust()

    def create_sauce(self):
        return TomatoSauce()


class CheeseFactory(PizzaFactory):
    def create_crust(self):
        return CheeseCrust()

    def create_sauce(self):
        return CreamSauce()


def get_factory(cheese):
    if cheese:
        return CheeseFactory()
    return ClassicFactory()


# Копіюються тільки інгредієнти
class Prototype:
    def clone(self):
        raise NotImplementedError


class Ingredients(Prototype):
    def __init__(self):
        self.items = []

    def add(self, name, price):
        self.items.append((name, price))

    def clone(self):
        new_ingredients = Ingredients()
        new_ingredients.items = copy.copy(self.items)
        return new_ingredients

    def names(self):
        return [item[0] for item in self.items]

    def total(self):
        return sum(item[1] for item in self.items)


# Створює набір інгредієнтів для піци з меню
class PizzaCreator:
    name = ""

    def create_ingredients(self):
        raise NotImplementedError


class MargheritaCreator(PizzaCreator):
    name = "Маргарита"

    def create_ingredients(self):
        ingredients = Ingredients()
        ingredients.add("моцарела", 20)
        ingredients.add("базилік", 5)
        return ingredients


class PepperoniCreator(PizzaCreator):
    name = "Пепероні"

    def create_ingredients(self):
        ingredients = Ingredients()
        ingredients.add("моцарела", 20)
        ingredients.add("пепероні", 30)
        return ingredients


class HawaiianCreator(PizzaCreator):
    name = "Гавайська"

    def create_ingredients(self):
        ingredients = Ingredients()
        ingredients.add("моцарела", 20)
        ingredients.add("шинка", 25)
        ingredients.add("ананас", 18)
        return ingredients


class Pizza:
    def __init__(self):
        self.name = ""
        self.crust = None
        self.sauce = None
        self.ingredients = Ingredients()

    def get_price(self):
        return 100 + self.crust.price + self.sauce.price + self.ingredients.total()

    def __str__(self):
        return ("Піца " + self.name + "\n"
                "  Бортики: " + self.crust.name + "\n"
                "  Соус: " + self.sauce.name + "\n"
                "  Інгредієнти: " + ", ".join(self.ingredients.names()) + "\n"
                "  Ціна: " + str(self.get_price()) + " грн")


# Покроково збирає піцу
class PizzaBuilder:
    def set_name(self, name):
        raise NotImplementedError

    def set_crust(self, crust):
        raise NotImplementedError

    def set_sauce(self, sauce):
        raise NotImplementedError

    def set_ingredients(self, ingredients):
        raise NotImplementedError

    def add_ingredient(self, name, price):
        raise NotImplementedError

    def build(self):
        raise NotImplementedError


class CustomPizzaBuilder(PizzaBuilder):
    def __init__(self):
        self.pizza = Pizza()

    def set_name(self, name):
        self.pizza.name = name
        return self

    def set_crust(self, crust):
        self.pizza.crust = crust
        return self

    def set_sauce(self, sauce):
        self.pizza.sauce = sauce
        return self

    def set_ingredients(self, ingredients):
        self.pizza.ingredients = ingredients
        return self

    def add_ingredient(self, name, price):
        self.pizza.ingredients.add(name, price)
        return self

    def build(self):
        return self.pizza


menu = {
    "1": MargheritaCreator,
    "2": PepperoniCreator,
    "3": HawaiianCreator,
}

extras = {
    "1": ("гриби", 15),
    "2": ("оливки", 12),
    "3": ("бекон", 25),
    "4": ("ананас", 18),
    "5": ("халапеньо", 10),
}

history = {}


def ask_yes_no(question):
    while True:
        answer = input(question + " (т/н): ").strip().lower()
        if answer == "т":
            return True
        if answer == "н":
            return False
        print("Введіть т або н")


def ask_choice(title, options):
    print(title)
    for key in options:
        print(" ", key, "-", options[key])
    while True:
        choice = input("Ваш вибір: ").strip()
        if choice in options:
            return choice
        print("Такого пункту немає")


def make_order():
    print("\n--- Нове замовлення ---")
    user = input("Крок 1. Ваше ім'я: ").strip().lower()

    cheese = ask_yes_no("Крок 2. Піца з сирними бортиками?")
    factory = get_factory(cheese)
    print("Обрана фабрика:", type(factory).__name__)

    previous = history.get(user)
    if previous is not None:
        print("Ваше попереднє замовлення:")
        print(previous)

    if previous is not None and ask_yes_no("Крок 3. Скопіювати попередні інгредієнти?"):
        name = previous.name + " (повтор)"
        ingredients = previous.ingredients.clone()
    else:
        names = {}
        for key in menu:
            names[key] = menu[key].name
        key = ask_choice("Крок 3. Оберіть піцу:", names)
        creator = menu[key]()
        name = creator.name
        ingredients = creator.create_ingredients()

    print("Крок 4. Збираємо піцу (Builder)")
    builder = CustomPizzaBuilder()
    builder.set_name(name)
    print("  - назва:", name)
    builder.set_crust(factory.create_crust())
    print("  - бортики:", builder.pizza.crust.name)
    builder.set_sauce(factory.create_sauce())
    print("  - соус:", builder.pizza.sauce.name)
    builder.set_ingredients(ingredients)
    print("  - інгредієнти:", ", ".join(ingredients.names()))

    while ask_yes_no("Крок 5. Додати ще інгредієнт?"):
        names = {}
        for key in extras:
            names[key] = extras[key][0] + " (+" + str(extras[key][1]) + " грн)"
        key = ask_choice("Інгредієнти:", names)
        builder.add_ingredient(extras[key][0], extras[key][1])
        print("  - додано:", extras[key][0])

    pizza = builder.build()
    history[user] = pizza

    print("\n--- Ваше замовлення ---")
    print(pizza)


def main():
    print("Ласкаво просимо до піцерії!")
    while True:
        make_order()
        if not ask_yes_no("\nЩе одне замовлення?"):
            print("Дякуємо!")
            break


if __name__ == "__main__":
    main()
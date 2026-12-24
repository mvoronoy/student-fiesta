
from copy import deepcopy


# ==========================================
# 1. ABSTRACT FACTORY
# Створення різних типів бортиків
# ==========================================

class NormalCrustFactory:
    def create_crust(self):
        return "Звичайний бортик", 0


class CheeseCrustFactory:
    def create_crust(self):
        return "Сирний бортик", 40


# ==========================================
# 2. SINGLETON
# Фабрика створюється лише один раз
# ==========================================

class Factory:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get_factory(self, cheese):
        if cheese:
            return CheeseCrustFactory()
        return NormalCrustFactory()


# ==========================================
# 3. FACTORY METHOD
# Створення різних видів піци
# ==========================================

class Pizza:
    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price


class PizzaCreator:
    def factory_method(self):
        raise NotImplementedError

    def create_pizza(self):
        return self.factory_method()


class MargaritaCreator(PizzaCreator):
    def factory_method(self):
        return Pizza("Маргарита", 150)


class PepperoniCreator(PizzaCreator):
    def factory_method(self):
        return Pizza("Пепероні", 180)


# ==========================================
# 4. PROTOTYPE
# Копіювання попереднього замовлення
# ==========================================

class PreviousOrder:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    def clone(self):
        return deepcopy(self.ingredients)


# ==========================================
# 5. BUILDER
# Покрокове створення замовлення
# ==========================================

class PizzaBuilder:
    def __init__(self, pizza, crust, crust_price):
        self.pizza = pizza
        self.crust = crust
        self.ingredients = []
        self.price = pizza.base_price + crust_price

    def add_ingredient(self, ingredient, price):
        self.ingredients.append((ingredient, price))
        self.price += price

    def add_ingredients(self, ingredients):
        for ingredient, price in ingredients:
            self.add_ingredient(ingredient, price)

    def build(self):
        return {
            "name": self.pizza.name,
            "crust": self.crust,
            "ingredients": self.ingredients.copy(),
            "price": self.price
        }


# ==========================================
# ОСНОВНА ПРОГРАМА
# ==========================================

print("================================")
print("       ПІЦЕРІЯ - ЗАМОВЛЕННЯ")
print("================================")

# Вибір бортика (Abstract Factory)

print("\nОберіть тип бортика:")
print("1 - Звичайний")
print("2 - Сирний")

while True:
    choice = input("Ваш вибір: ")
    if choice in ("1", "2"):
        break
    print("Невірний вибір. Спробуйте ще раз.")

cheese = choice == "2"

factory = Factory()
crust_factory = factory.get_factory(cheese)

crust, crust_price = crust_factory.create_crust()

print("Обрано:", crust)


# Вибір піци (Factory Method)

print("\nОберіть піцу:")
print("1 - Маргарита (150 грн)")
print("2 - Пепероні (180 грн)")

while True:
    choice = input("Ваш вибір: ")
    if choice == "1":
        creator = MargaritaCreator()
        break
    elif choice == "2":
        creator = PepperoniCreator()
        break
    print("Невірний вибір. Спробуйте ще раз.")

pizza = creator.create_pizza()

print("Обрано піцу:", pizza.name)


# Створення замовлення (Builder)

builder = PizzaBuilder(pizza, crust, crust_price)


# Попереднє замовлення (Prototype)

previous = PreviousOrder([
    ("Томатний соус", 15),
    ("Моцарела", 30)
])

print("\nПопереднє замовлення містить:")
for ingredient, price in previous.ingredients:
    print("-", ingredient)

use_previous = input(
    "\nПовторити попередні інгредієнти? (так/ні): "
).lower()

if use_previous == "так":
    copied_ingredients = previous.clone()
    builder.add_ingredients(copied_ingredients)
    print("Попередні інгредієнти успішно скопійовано.")


# Додавання нових інгредієнтів (Builder)

prices = {
    "1": ("Пепероні", 35),
    "2": ("Гриби", 20),
    "3": ("Оливки", 15),
    "4": ("Кукурудза", 18)
}

print("\nДодайте інгредієнти:")
print("1 - Пепероні (35 грн)")
print("2 - Гриби (20 грн)")
print("3 - Оливки (15 грн)")
print("4 - Кукурудза (18 грн)")
print("0 - Завершити додавання")

while True:
    choice = input("Ваш вибір: ")

    if choice == "0":
        break

    if choice in prices:
        ingredient, price = prices[choice]
        builder.add_ingredient(ingredient, price)
        print("Додано:", ingredient)
    else:
        print("Невірний вибір. Спробуйте ще раз.")


# Формування готового замовлення

order = builder.build()

print("\n================================")
print("       ВАШЕ ЗАМОВЛЕННЯ")
print("================================")

print("Піца:", order["name"])
print("Бортик:", order["crust"])

print("Інгредієнти:")
for ingredient, price in order["ingredients"]:
    print("-", ingredient, "-", price, "грн")

print("--------------------------------")
print("Загальна вартість:", order["price"], "грн")


# Оплата та доставка

paid = input("\nОплатити замовлення? (так/ні): ").lower()

if paid == "так":
    print("\nОплата успішна!")
    print("Статус: Замовлення прийнято.")
    print("Статус: Піца готується.")
    print("Статус: Замовлення передано кур'єру.")
    print("Статус: Піцу доставлено!")
else:
    print("\nЗамовлення не оплачено.")
    print("Оплата не виконана.")

print("\nДякуємо за замовлення!")

from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass, field


@dataclass
class PizzaOrder:
    order_type: str = ""
    crust: str = ""
    sauce: str = ""
    ingredients: list[str] = field(default_factory=list)
    delivery_type: str = ""
    address: str = ""

    def show_summary(self) -> None:
        items = ", ".join(self.ingredients) if self.ingredients else "немає"
        print("=== ПІДСУМОК ЗАМОВЛЕННЯ ===")
        print(f"Тип: {self.order_type}")
        print(f"Основа: {self.crust} | Соус: {self.sauce}")
        print(f"Інгредієнти: {items}")
        print(f"Доставка: {self.delivery_type} ({self.address})")
        print("============================\n")


# 1. PROTOTYPE — копіювання інгредієнтів із попереднього замовлення
class IngredientPrototype(ABC):
    @abstractmethod
    def clone(self) -> "IngredientPrototype":
        pass


@dataclass
class OrderIngredientsPrototype(IngredientPrototype):
    ingredients: list[str]

    def clone(self) -> "OrderIngredientsPrototype":
        return deepcopy(self)


# 2. ABSTRACT FACTORY — стратегія сирних бортиків (з бортиком або без)
class PizzaStrategyFactory(ABC):
    @abstractmethod
    def create_crust(self) -> str:
        pass

    @abstractmethod
    def create_sauce(self) -> str:
        pass


class CheeseBorderFactory(PizzaStrategyFactory):
    def create_crust(self) -> str:
        return "Тісто з сирними бортиками"

    def create_sauce(self) -> str:
        return "Томатний соус з базиліком"


class NoCheeseBorderFactory(PizzaStrategyFactory):
    def create_crust(self) -> str:
        return "Класичне тісто без бортиків"

    def create_sauce(self) -> str:
        return "Вершковий соус"


# 3. SINGLETON + 4. FACTORY METHOD
class PizzaOrderFactory:
    _instance: "PizzaOrderFactory | None" = None

    def __new__(cls) -> "PizzaOrderFactory":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def create_order(self, has_previous_order: bool) -> PizzaOrder:
        order_type = "Повторне замовлення" if has_previous_order else "Нове замовлення"
        return PizzaOrder(order_type=order_type)


# 5. BUILDER — покрокове збирання замовлення
class PizzaOrderBuilder:
    def __init__(self, has_previous_order: bool) -> None:
        self.order = PizzaOrderFactory().create_order(has_previous_order)
        print(f"[Крок 1] Ініціалізовано: {self.order.order_type}")

    def apply_strategy(self, factory: PizzaStrategyFactory) -> "PizzaOrderBuilder":
        self.order.crust = factory.create_crust()
        self.order.sauce = factory.create_sauce()
        print(f"[Крок 2] Обрано стратегію: {self.order.crust}, {self.order.sauce}")
        return self

    def copy_previous_ingredients(
        self, prototype: OrderIngredientsPrototype | None
    ) -> "PizzaOrderBuilder":
        if prototype is not None:
            copied = prototype.clone()
            self.order.ingredients = copied.ingredients
            print(f"[Крок 3] Скопійовано через Prototype: {self.order.ingredients}")
        else:
            print("[Крок 3] Попереднього замовлення немає — чистий список інгредієнтів")
        return self

    def add_ingredient(self, ingredient: str) -> "PizzaOrderBuilder":
        self.order.ingredients.append(ingredient)
        print(f"[Крок 4] Додано інгредієнт: {ingredient}")
        return self

    def set_delivery(self, delivery_type: str, address: str) -> "PizzaOrderBuilder":
        self.order.delivery_type = delivery_type
        self.order.address = address
        print(f"[Крок 5] Доставка: {delivery_type} -> {address}")
        return self

    def build(self) -> PizzaOrder:
        print("[Готово] Замовлення сформовано.\n")
        return self.order


if __name__ == "__main__":
    # Перевірка Singleton
    f1 = PizzaOrderFactory()
    f2 = PizzaOrderFactory()
    assert f1 is f2, "Singleton не працює!"

    # Приклад 1: клієнт уже замовляв піцу — копіюємо інгредієнти через Prototype
    previous_order = OrderIngredientsPrototype(["Пепероні", "Моцарела", "Печериці"])

    order_1 = (
        PizzaOrderBuilder(has_previous_order=True)
        .apply_strategy(CheeseBorderFactory())
        .copy_previous_ingredients(previous_order)
        .add_ingredient("Халапеньйо")
        .set_delivery("Кур'єр", "вул. Сумська, 25")
        .build()
    )
    order_1.show_summary()

    # Приклад 2: новий клієнт без історії замовлень
    order_2 = (
        PizzaOrderBuilder(has_previous_order=False)
        .apply_strategy(NoCheeseBorderFactory())
        .copy_previous_ingredients(None)
        .add_ingredient("Шинка")
        .add_ingredient("Кукурудза")
        .set_delivery("Самовивіз", "Склад №1, просп. Науки, 14")
        .build()
    )
    order_2.show_summary()
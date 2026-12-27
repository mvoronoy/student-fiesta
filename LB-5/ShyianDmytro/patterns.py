import copy


class Pizza:
    def __init__(self, crust):
        self.crust = crust
        self.ingredients = []

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Піца ({self.crust}): {', '.join(self.ingredients)}"


class PizzaBuilder:
    def __init__(self, crust):
        self.pizza = Pizza(crust)

    def add(self, ingredient):
        print(f"  додано: {ingredient}")
        self.pizza.ingredients.append(ingredient)
        return self

    def build(self):
        return self.pizza


class PizzaFactory:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def create_builder(self):
        raise NotImplementedError


class CheeseCrustFactory(PizzaFactory):
    _instance = None

    def create_builder(self):
        return PizzaBuilder("сирні бортики")


class ClassicCrustFactory(PizzaFactory):
    _instance = None

    def create_builder(self):
        return PizzaBuilder("звичайні бортики")


def get_factory(cheese_crust):
    if cheese_crust:
        return CheeseCrustFactory()
    return ClassicCrustFactory()


print("1. Нове замовлення, клієнт обрав сирні бортики")
factory = get_factory(True)
print(f"  фабрика: {type(factory).__name__}")

print("2. Додаємо інгредієнти")
first = factory.create_builder().add("томатний соус").add("моцарела").add("пепероні").build()
print(f"  результат: {first}")

print("3. Повторне замовлення того ж клієнта, копіюємо попереднє")
second = first.clone()
second.ingredients.append("гриби")
print(f"  копія + гриби: {second}")
print(f"  попереднє не змінилось: {first}")

print("4. Перевірка Singleton")
print(f"  get_factory(True) is get_factory(True): {get_factory(True) is get_factory(True)}")
print(f"  get_factory(False) is get_factory(False): {get_factory(False) is get_factory(False)}")

print("5. Замовлення зі звичайними бортиками")
third = get_factory(False).create_builder().add("вершковий соус").add("курка").add("ананас").build()
print(f"  результат: {third}")

print("\nОстаточні замовлення:")
for p in (first, second, third):
    print(f"  {p}")
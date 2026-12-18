#
#   Fix violation of Open/Closed Principle (OCP)
#   Software entities should be open for extension but closed for modification.
#
# Було: новий тип клієнта вимагав правки if/elif у DiscountCalculator.
# Стало: кожна знижка це окрема стратегія; новий тип додається новим класом,
# а DiscountCalculator не змінюється.

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, price: float) -> float:
        pass


class NoDiscount(DiscountStrategy):
    def apply(self, price):
        return price


class RegularDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.95


class VipDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.80


class EmployeeDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.50


class DiscountCalculator:
    def calculate(self, strategy: DiscountStrategy, price: float) -> float:
        return strategy.apply(price)


# Розширення без зміни існуючого коду:
class StudentDiscount(DiscountStrategy):
    def apply(self, price):
        return price * 0.90


if __name__ == "__main__":
    calc = DiscountCalculator()
    for s in (NoDiscount(), RegularDiscount(), VipDiscount(),
              EmployeeDiscount(), StudentDiscount()):
        print(type(s).__name__, calc.calculate(s, 100))
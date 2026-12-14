#   Новий тип знижки додається новим класом, без зміни наявного коду.
from abc import ABC, abstractmethod


class Discount(ABC):
    @abstractmethod
    def apply(self, price):
        pass


class NoDiscount(Discount):
    def apply(self, price):
        return price


class RegularDiscount(Discount):
    def apply(self, price):
        return price * 0.95


class VipDiscount(Discount):
    def apply(self, price):
        return price * 0.80


class EmployeeDiscount(Discount):
    def apply(self, price):
        return price * 0.50


class DiscountCalculator:
    def calculate(self, discount, price):
        return discount.apply(price)


calculator = DiscountCalculator()
for discount in [NoDiscount(), RegularDiscount(), VipDiscount(), EmployeeDiscount()]:
    print(f"{type(discount).__name__}: {calculator.calculate(discount, 100):.2f}")
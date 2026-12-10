from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, price: float) -> float:
        pass


class RegularDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.95


class VipDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.80


class EmployeeDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.50


class NoDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price


class DiscountCalculator:
    def calculate(self, strategy: DiscountStrategy, price: float) -> float:
        return strategy.apply(price)


if __name__ == "__main__":
    calc = DiscountCalculator()
    print("Regular:", calc.calculate(RegularDiscount(), 100.0))
    print("VIP:", calc.calculate(VipDiscount(), 100.0))
    print("Employee:", calc.calculate(EmployeeDiscount(), 100.0))
    print("Guest:", calc.calculate(NoDiscount(), 100.0))
#   Метод fly() є лише в тих птахів, які справді літають.
from abc import ABC, abstractmethod


class Bird:
    def eat(self):
        print(f"{type(self).__name__} is eating")


class FlyingBird(Bird, ABC):
    @abstractmethod
    def fly(self):
        pass


class Sparrow(FlyingBird):
    def fly(self):
        print("Sparrow is flying")


class Penguin(Bird):
    def swim(self):
        print("Penguin is swimming")


def make_bird_fly(bird: FlyingBird):
    bird.fly()


for bird in [Sparrow(), Penguin()]:
    bird.eat()

make_bird_fly(Sparrow())
Penguin().swim()
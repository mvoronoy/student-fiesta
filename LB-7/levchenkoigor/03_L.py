#
#  Fix violation of  Liskov Substitution Principle (LSP)
# Objects of a superclass should be replaceable with objects of its subclasses without breaking program correctness.
#
# Було: Penguin успадковував fly() і кидав виняток, тож не міг замінити Bird.
# Стало: fly() винесено в окрему абстракцію FlyingBird; Penguin її не успадковує.

from abc import ABC, abstractmethod


class Bird(ABC):
    @abstractmethod
    def move(self):
        pass


class FlyingBird(Bird):
    @abstractmethod
    def fly(self):
        pass

    def move(self):
        self.fly()


class Sparrow(FlyingBird):
    def fly(self):
        print("Sparrow is flying")


class Penguin(Bird):
    def move(self):
        print("Penguin is swimming")


def make_bird_fly(bird: FlyingBird):
    bird.fly()


def make_bird_move(bird: Bird):
    bird.move()


if __name__ == "__main__":
    birds = [Sparrow(), Penguin()]

    for bird in birds:
        make_bird_move(bird)      # працює для будь-якого птаха

    make_bird_fly(Sparrow())      # fly лише для тих, хто вміє літати
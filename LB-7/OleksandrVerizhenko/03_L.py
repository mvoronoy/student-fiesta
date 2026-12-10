class Bird:
    def __init__(self, name: str):
        self.name = name


class FlyingBird(Bird):
    def fly(self) -> None:
        print(f"{self.name} is flying")


class Sparrow(FlyingBird):
    def __init__(self):
        super().__init__("Sparrow")


class Penguin(Bird):
    def __init__(self):
        super().__init__("Penguin")

    def swim(self) -> None:
        print(f"{self.name} is swimming")


def make_bird_fly(bird: FlyingBird) -> None:
    bird.fly()


if __name__ == "__main__":
    flying_birds: list[FlyingBird] = [Sparrow()]
    for bird in flying_birds:
        make_bird_fly(bird)

    penguin = Penguin()
    penguin.swim()
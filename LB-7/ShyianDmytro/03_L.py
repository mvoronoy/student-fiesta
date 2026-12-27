class Bird:
    def move(self):
        print("Bird is moving")


class FlyingBird(Bird):
    def fly(self):
        print("Flying...")


class Sparrow(FlyingBird):
    def fly(self):
        print("Sparrow is flying")


class Penguin(Bird):
    def move(self):
        print("Penguin is swimming")


def make_bird_fly(bird):
    bird.fly()


def make_bird_move(bird):
    bird.move()


for bird in [Sparrow(), Penguin()]:
    make_bird_move(bird)

for bird in [Sparrow()]:
    make_bird_fly(bird)
#L — Liskov Substitution Principle
#A child class should be usable in place of its parent without breaking expected behaviour.
class Bird:
    pass


class FlyingBird(Bird):

    def fly(self):
        print("Flying")


class Penguin(Bird):

    def swim(self):
        print("Swimming")
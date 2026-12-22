#Composition and Aggregation
#These are two important object relationships.
#They help us design maintainable software instead of creating unnecessarily complic
#A. Composition
#Composition represents a strong ownership relationship.
#An object owns or manages another object as part of its structure.
class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car started")


car = Car()
car.start_car()
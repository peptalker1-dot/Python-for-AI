#Properties – Professional Python
#A property lets you access a method like an attribute.
class Model:

    def __init__(self, accuracy):
        self._accuracy = accuracy

    @property
    def accuracy(self):
        return self._accuracy

    @accuracy.setter
    def accuracy(self, value):

        if not 0 <= value <= 100:
            raise ValueError("Accuracy must be between 0 and 100")

        self._accuracy = value


model = Model(90)

print(model.accuracy)

model.accuracy = 95
print(model.accuracy)
#E. __add__()
#Defines the behaviour of the + operator for your objects.
class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __repr__(self):
        return f"Number({self.value})"


a = Number(10)
b = Number(20)

print(a + b)
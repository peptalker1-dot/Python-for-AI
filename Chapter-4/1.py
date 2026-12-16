#Four Pillars of OOP
#Encapsulation means keeping data and the methods that operate on it together, 
# while controlling how that data is accessed or modified.
class AIModel:

    def __init__(self, name, temperature):
        self.name = name
        self.__temperature = temperature

    def get_temperature(self):
        return self.__temperature

    def set_temperature(self, value):

        if 0 <= value <= 2:
            self.__temperature = value
            print("Temperature updated")

        else:
            print("Invalid temperature")


model = AIModel("GPT", 0.7)

print(model.name)
print(model.get_temperature())

model.set_temperature(1.2)
model.set_temperature(5)

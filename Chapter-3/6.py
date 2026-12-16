##Class: A blueprint for creating objects.
#Object: An actual instance created from a class.
class AIModel:

    def __init__(self, name, accuracy):
        self.name = name
        self.accuracy = accuracy

    def display_info(self):
        print("Model:", self.name)
        print("Accuracy:", self.accuracy)


# Creating objects
model1 = AIModel("Neural Network", 95.5)
model2 = AIModel("Random Forest", 91.2)

model1.display_info()
model2.display_info()
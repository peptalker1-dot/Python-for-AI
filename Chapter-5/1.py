#Instance Methods, Class Methods and Static Methods
#Python has three important method types.
#Method	First parameter	Purpose
#Instance method	self	Works with object data
#Class method	cls	Works with class-level data
##Static method	None automatically	Utility functionality
class AIModel:

    framework = "PyTorch"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        return self.name

    # Class method
    @classmethod
    def change_framework(cls, framework):
        cls.framework = framework

    # Static method
    @staticmethod
    def validate_accuracy(value):
        return 0 <= value <= 100


model = AIModel("Neural Network")

print(model.display())

AIModel.change_framework("TensorFlow")

print(AIModel.framework)

print(AIModel.validate_accuracy(95))
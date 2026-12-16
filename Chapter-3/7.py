#nstance Variables vs Class Variables
#This distinction is very important when building AI applications.
#Instance variables
#Belong to individual objects.
#Class variables
#hared at the class level by instances unless overridden.
class AIModel:

    framework = "Python"  # Class variable

    def __init__(self, name, version):
        self.name = name      # Instance variable
        self.version = version

model1 = AIModel("Chatbot", 1)
model2 = AIModel("Image Classifier", 2)

print(model1.name)
print(model2.name)

print(model1.framework)
print(model2.framework)
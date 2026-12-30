#Polymorphism means different objects can respond to the same operation in different way
class TextModel:

    def predict(self):
        print("Predicting text")


class ImageModel:

    def predict(self):
        print("Predicting image")


class AudioModel:

    def predict(self):
        print("Predicting audio")


models = [
    TextModel(),
    ImageModel(),
    AudioModel()
]

for model in models:
    model.predict()
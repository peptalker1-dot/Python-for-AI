#Inheritance – Reusing Code;->Inheritance allows one class to acquire functionality from another class.
#- Base class: AIModel
#- Child class: TextModel
#- Child class: ImageModel
class AIModel:

    def __init__(self, name):
        self.name = name

    def load_model(self):
        print(self.name, "model loaded")


class TextModel(AIModel):

    def generate_text(self):
        print("Generating text...")


class ImageModel(AIModel):

    def generate_image(self):
        print("Generating image...")


text = TextModel("GPT")
image = ImageModel("Stable Diffusion")

text.load_model()
text.generate_text()

image.load_model()
image.generate_image()
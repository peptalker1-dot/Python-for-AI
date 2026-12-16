#The super() function
#super() lets a child class access methods from its parent class.
class AIModel:

    def __init__(self, name):
        self.name = name


class TextModel(AIModel):

    def __init__(self, name, max_tokens):

        super().__init__(name)

        self.max_tokens = max_tokens


model = TextModel("GPT", 2000)

print(model.name)
print(model.max_tokens)
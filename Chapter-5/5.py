#Multilevel Inheritance
#A class inherits from a child class, creating a chain of inheritance.
class AIModel:

    def load_model(self):
        print("Loading model")


class LanguageModel(AIModel):

    def tokenize(self):
        print("Tokenizing text")


class ChatModel(LanguageModel):

    def generate_response(self):
        print("Generating response")


chat = ChatModel()

chat.load_model()
chat.tokenize()
chat.generate_response()
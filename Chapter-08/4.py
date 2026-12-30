#D — Dependency Inversion Principle
#High-level modules should depend on abstractions, not concrete implementations.
class OpenAIService:

    def generate(self):
        return "OpenAI response"


class Chatbot:

    def __init__(self):
        self.model = OpenAIService()
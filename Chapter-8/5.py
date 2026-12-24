#The chatbot is tightly coupled to OpenAI.
from abc import ABC, abstractmethod


class AIProvider(ABC):

    @abstractmethod
    def generate(self, prompt):
        pass


class OpenAIProvider(AIProvider):

    def generate(self, prompt):
        return "OpenAI response"


class ClaudeProvider(AIProvider):

    def generate(self, prompt):
        return "Claude response"


class Chatbot:

    def __init__(self, provider: AIProvider):
        self.provider = provider

    def chat(self, prompt):
        return self.provider.generate(prompt)


bot = Chatbot(OpenAIProvider())

print(bot.chat("Explain Python"))
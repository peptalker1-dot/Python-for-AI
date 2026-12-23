#Open for extension, closed for modification.
#You should be able to introduce new implementations without repeatedly modifying stable existing code.
from abc import ABC, abstractmethod


class AIProvider(ABC):

    @abstractmethod
    def generate(self):
        pass


class OpenAI(AIProvider):

    def generate(self):
        print("OpenAI response")


class Claude(AIProvider):

    def generate(self):
        print("Claude response")


def run_model(model):
    model.generate()


run_model(OpenAI())
run_model(Claude())
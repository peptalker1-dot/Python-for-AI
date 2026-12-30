#Abstraction – Hiding Implementation Details
#Abstraction allows you to define what a class must do without specifying exactly how every implementation works.
from abc import ABC, abstractmethod


class AIModel(ABC):

    @abstractmethod
    def predict(self, data):
        pass


class TextAI(AIModel):

    def predict(self, data):
        return "Text prediction: " + data


class SentimentAI(AIModel):

    def predict(self, data):
        return "Sentiment analysis completed"


model1 = TextAI()
model2 = SentimentAI()

print(model1.predict("Hello AI"))
print(model2.predict("I love Python"))
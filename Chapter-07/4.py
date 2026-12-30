#Properties and Getters/Setters
#A property lets you access a method as though it were an attribute.
class ModelConfig:

    def __init__(self, temperature):
        self.temperature = temperature

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):

        if not 0 <= value <= 2:
            raise ValueError("Temperature must be between 0 and 2")

        self._temperature = value


config = ModelConfig(0.7)

print(config.temperature)

config.temperature = 1.2

print(config.temperature)
#I — Interface Segregation Principle
#Don't force classes to implement methods they don't need.
class AIProvider:

    def generate(self):
        pass

    def train(self):
        pass

    def create_image(self):
        pass
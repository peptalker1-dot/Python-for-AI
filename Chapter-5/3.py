#Factory method
#A factory method is an alternative way of creating an object.
class AIModel:

    def __init__(self, name, version):
        self.name = name
        self.version = version

    @classmethod
    def from_string(cls, data):

        name, version = data.split(",")

        return cls(name, version)


model = AIModel.from_string("GPT,5")

print(model.name)
print(model.version)
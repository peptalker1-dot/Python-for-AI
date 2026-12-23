#G. __call__()
#Makes an object callable like a function.
class AIModel:

    def __call__(self, prompt):
        return f"AI processing: {prompt}"


model = AIModel()

print(model("Explain Python"))
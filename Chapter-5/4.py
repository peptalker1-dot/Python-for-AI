#A static method is a method placed inside a class namespace that doesn't automatically receive self or cls.
#It is useful for related utility operations
class PromptValidator:

    @staticmethod
    def validate(prompt):

        if not prompt.strip():
            return False

        return True


print(PromptValidator.validate("Explain AI"))
print(PromptValidator.validate(""))
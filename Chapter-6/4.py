#__repr__()
#Defines a developer-oriented representation of an object.
class Student:

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student(name={self.name!r})"


student = Student("Manjesh")

print(repr(student))
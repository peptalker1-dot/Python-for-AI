#Magic methods are special methods in Python that begin and end with double underscores.
#That's why they're called dunder methods (double underscore).
#__init__()
#__str__()
#__repr__()
#__len__()
#__add__()
#__eq__()
#__call__()
#__iter__()
#__next__()
#A. __init__()
#Initializes an object after it has been created.
class Student:

    def __init__(self, name):
        self.name = name


student = Student("Manjesh")
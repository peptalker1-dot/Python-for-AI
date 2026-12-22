#B. __str__()
#Defines a user-friendly string representation
class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student: {self.name}"


student = Student("Manjesh")

print(student)
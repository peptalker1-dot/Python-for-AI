#Dataclasses
#A dataclass is a Python feature for creating data-focused classes with less boilerplate.
from dataclasses import dataclass


@dataclass
class Student:

    name: str
    age: int


student = Student("Manjesh", 22)

print(student)
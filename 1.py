#F. __eq__()
#Defines equality comparison using ==.
class Student:

    def __init__(self, roll_no):
        self.roll_no = roll_no

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.roll_no == other.roll_no


s1 = Student(101)
s2 = Student(101)

print(s1 == s2)
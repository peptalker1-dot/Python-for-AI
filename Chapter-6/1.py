#B. Aggregation
#Aggregation represents a weaker ownership relationship.
#An object references another independently existing object.
class Employee:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, employee):
        self.employee = employee


employee = Employee("Manjesh")

department = Department(employee)

print(department.employee.name)
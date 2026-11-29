import salary
class Employee:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal

    def display(self):
        print(self.name)
        salary.salary(self.sal)

e=Employee("anna",100000)
e.display()
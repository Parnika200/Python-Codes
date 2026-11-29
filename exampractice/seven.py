class Person:
    def __init__(self,name):
        self.name=name

    def display(self):
        print(self.name)

class Student(Person):
    def __init__(self,name,marks):
        super().__init__(name)
        self.marks=marks

    def display(self):
        super().display()
        print(self.marks)

    def __add__(self,other):
        print(self.marks+other.marks)


s=Student("anna",90)
s2=Student("jack",90)
s.display()
s2.display()
s+s2
        
        
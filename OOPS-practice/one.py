class Parent:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Student(Parent):
    def __init__(self,name,age,marks):
        super().__init__(name,age)
        self.marks=marks
    def dis(self):
        print(self.name,self.age)

p=Parent("anna",10)
s=Student("anna",10,200)
s.dis()

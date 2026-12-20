class Emp:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal

class Manager(Emp):
    def __init__(self,name,sal,dep):
        super().__init__(name,sal)
        self.dep=dep

    def dis(self):
        print(self.name,self.dep)

m=Manager("anna",100,"IT")
m.dis()
        
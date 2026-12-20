class Dis:
    def __init__(self,feet,inc):
        self.feet=feet
        self.inc=inc

    def __add__(self,other):
        print(self.feet+other.feet)
        print(self.inc+other.inc)

d=Dis(10,2)
d2=Dis(20,3)
d+d2
        
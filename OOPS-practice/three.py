class Num:
    def __init__(self,n):
        self.n=n
    def isEven(self):
        if self.n%2==0:
            print("even")
        else:
            print("odd")

n=Num(10)
n.isEven()
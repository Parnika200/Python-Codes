class Bank:
    def __init__(self,bal):
        self.bal=bal

    name="IDBI"

    def changename(cls,name):
        cls.name=name
        print(cls.name)

    def balance(self,bal):
        if bal<0:
            print("cannot be 0")
        else:
            self.bal=bal

b=Bank(1000)
print(Bank.name)
Bank.changename(Bank,"HDFC")

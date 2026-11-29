class Custom(Exception):
    pass

class Bank:
    def __init__(self,name):
        self.name=name
        self.__bal=0

    def getBal(self):
        print("balance is",self.__bal)

    def setBal(self,bal):
        try:
            if bal<0:
                raise Custom("balance cannot be 0")
            else:
                self.__bal=bal
        except Custom as e:
            print(e)

    def withdraw(self,amt):
        try:
            if amt>self.__bal:
                raise Custom("amt cannot be> bal")
            else:
                self.__bal-=amt
                print("bal after withdrawing",self.__bal)
        except Custom as e:
            print(e)

    def deposit(self,amt):
        try:
            if amt<0:
                raise Custom("amt cannot be <0")
            else:
                self.__bal+=amt
                print("balance after deposit",self.__bal)
        except Custom as e:
            print(e)


b=Bank("IDBI")
b.setBal(1000)
b.getBal()
b.withdraw(200)
b.deposit(90000)


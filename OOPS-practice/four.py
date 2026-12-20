class Prod:
    def __init__(self,name,price):
        self.name=name
        self.__price=price
    def get(self):
        print(self.__price)
    def set(self,sal):
        if sal<0:
            print("invalid")
        else:
            self.__pric
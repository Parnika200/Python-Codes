import random
import datetime

class Book:
    def __init__(self,id,name,price):
        self.name=name
        self.id=id
        self.__price=price

    def dis(self):
        print("id",self.id)
        print("name",self.name)
        print("price",self.price)

    def getPrice(self):
        return self.__price

    def setPrice(self,p):
        if p<0:
            print("invalid")
        else:
           self.__price=p

    def __eq__(self, other):
        return self.__price==other.__price
        

class Library:
    def __init__(self):
        self.books=[]

    def add(self,b):
       self.books.append(b)

    def issue(self):
        name=input("book to issue")
        if name not in self.books:
            print("book not available")
        else:
          print("book issued",datetime.datetime.today)

b=Book(101,"A",1000)
b2=Book(102,"B",1000)
r=b==b2
print(r)
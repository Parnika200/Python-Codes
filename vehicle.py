import random
import datetime

class Vehicle:
    def __init__(self,id,name,rent,member,a):
        self.id=id
        self.name=name
        self.__rent=rent
        self.member=member
        self.a=a

    def dis(self):
        print("id",self.id)
        print("name",self.name)
        print("rent",self.__rent)
        print("available",self.a)

    def setRent(self,r):
        try:
            if r<0:
                raise ValueError("rent is 0")
            else:
                self.__rent=r
        except ValueError as e:
            print(e)

    def calculate_rent(self,days):
        
        if self.member:
            if days>5:
                disc=self.__rent*0.15
                print("15% disc applied",self.__rent-disc)
            else:
              disc=self.__rent*0.10
              print("10% disc applied",self.__rent-disc)
        elif days>5:
             disc=self.__rent*0.05
             print("5% disc applied",self.__rent-disc)
        else:
            print("no disc",self.__rent)

class Agency:
    def __init__(self):
        self.vehicles=[]

    def add(self,v):
        self.vehicles.append(v)

    def dis(self):
        for v in self.vehicles:
            v.dis()

    def search(self):
        id=int(input("id"))
        for v in self.vehicles:
            if v.id==id:
                print("found")
                break
        else:
            print("not found")

    def rent(self):
        name=input("name")
        for v in self.vehicles:
            if v.name==name:
               if v.a:
                 i=random.randint(1,100)
                 date=datetime.datetime.today()
                 print("rented,id",i,"rented on",date)
                 v.a=False
                 break
        print("not available")

    
class Electric(Vehicle):
    def calculate_rent(self, days):
         
                if self.member:
                    if days>5:
                        disc=self.__rent*0.15
                        print("15% disc applied",(self.__rent-disc)+150)
                    else:
                      disc=self.__rent*0.10
                      print("10% disc applied",(self.__rent-disc)+150)
                elif days>5:
                     disc=self.__rent*0.05
                     print("5% disc applied",(self.__rent-disc)+150)
                else:
                    print("no disc",self.__rent+150)
        

    


v1=Vehicle(101,"alto",1000,True,True)
v2=Vehicle(102,"BMW",3000,False,True)
a=Agency()
a.add(v1)
a.add(v2)
a.dis()
a.rent()

    
    


class Engine:
    def start(self):
        print("engine is starting")

class Car:
    def __init__(self):
        self.engine=Engine()

    def drive(self):
        self.engine.start()

c=Car()
c.drive()
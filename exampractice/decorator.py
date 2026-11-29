import time

def decorator(fun):
    def wrapper():
        start=time.time()
        print("fun started",start)
        fun()
        end=time.time()
        print("fun finished",end)
        print("time to execute",end-start)
    return wrapper

@decorator
def fun():
    print("function is executing")

fun()
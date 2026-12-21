import time
def decorator(fun):
    start=time.time()
    print(start)
    fun()
    end=time.time()
    print(end)


@decorator
def fun():
    for i in range(100):
        print(i,end="")
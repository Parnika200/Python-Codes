def decorator(fun):
    def wrapper():
        print("started")
        fun()
        print("ended")
    return wrapper

@decorator
def fun():
    print("hello")

fun()
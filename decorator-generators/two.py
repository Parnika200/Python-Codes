def decorator(fun):
    def wrapper(a,b):
        print("started")
        fun(a,b)
    return wrapper

@decorator
def fun(a,b):
    print(a+b)

fun(8,9)
def decorator(fun): 
    def wrapper():
        n=input("enter message")
        print(n)
        fun()
    return wrapper

@decorator
def fun():
    print("hello")

fun()
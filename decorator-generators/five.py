def start(fun):
    def wrapper():
        print("******")
        fun()
    return wrapper

def end(fun):
    def wrapper():
        fun()
        print("###")
    return wrapper

@start
@end
def fun():
    print("hello")

fun()
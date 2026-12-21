def gen():
    l=[10,20,30,40,50,60,70,80,100]
    for i in l:
        yield i

def decorator(fun):
    def wrapper():
        print("student result")
        fun()
    return wrapper

@decorator
def fun():
    for i in gen():
        if i>40:
            print(i,"passed")
        else:
            print(i,"failed")

fun()
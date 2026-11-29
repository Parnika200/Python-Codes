def fun(a,*args,**kwargs):
    print(a)
    print(args)
    for key,value in kwargs.items():
        print(key,value)

fun(20,30,40,name="anna")
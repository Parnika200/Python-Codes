def gen():
    for i in range(1,10,2):
        yield i

g=gen()
print(next(g))
print(next(g))
print(next(g))
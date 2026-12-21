def gen():
    for i in range(16):
        yield i

for i in gen():
    print(i)
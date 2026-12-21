def gen():
    l=[1,2,3,4,5,6,7]
    for i in l:
        if i%2==0:
            yield i

for i in gen():
    print(i)
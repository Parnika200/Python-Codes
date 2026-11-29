import random
def ids():
    for i in range(5):
        id=random.randint(101,106)
        yield id


for i in ids():
    print(i)
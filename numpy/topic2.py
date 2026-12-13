# array creation

import numpy as np

a=np.arange(1,16)
print(a)

z=np.zeros((3,3))
print(z)

f=np.full((4,2),5)
print(f)

l=np.linspace(0,100,5)
print(l)

e=np.eye(4)
print(e)

r=np.random.randint(10,50,8)
print(r)

even=np.arange(2,31,2)
print(even)

c=np.full((4,2),9,dtype=float)
print(c)
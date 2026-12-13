import numpy as np

a=np.array([10,20,30,40])
print(a)

b=np.arange(5,21,5)
print(b*3)

c=np.array([(2,3)])
print(c.ndim)

d=np.random.randint(1,10,size=5)
print(d)
print(d-5)

e=np.array([[[20,10],[20,20],[40,50]]])
print(e.ndim)
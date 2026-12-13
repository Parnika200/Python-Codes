import numpy as np

marks = np.arange(40, 52).reshape(3,4)
print(marks.size)
print(marks.shape)
print(marks.ndim)

a=np.arange(1,25).reshape(4,-1) #auto calculate cols
print(a)

b=np.arange(1,13).reshape(3,4)
print(b)

c=np.array([[10,20],[30,40]])
print(c.flatten())
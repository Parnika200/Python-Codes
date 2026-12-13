#array properties

import numpy as np

#A college stores marks of 3 students in 4 subjects in a 2-D NumPy array. Create the array using the given data. Print its number of dimensions,shape, total number of marks and data type.

marks=np.array([
    [80,90,40,50],
    [50,60,70,40],
    [80,90,70,88]
])

print(marks.size)
print(marks.ndim)
print(marks.shape)
print("total marks",sum(marks))


o=np.ones((4,2))
print(o.size)
print(o.shape)
print(o.itemsize)
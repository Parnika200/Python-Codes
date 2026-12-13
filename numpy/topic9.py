import numpy as np

a=np.array([10,20,30])
b=np.array([1.1,1.1,1.1])
c=np.array(["A","b","C"])
print(a+b) # auto converted to float
print(np.concatenate((a,c))) #auto converted to str
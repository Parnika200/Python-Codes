import numpy as np

a1=np.array([10,20,30])
a2=np.array([[10,20,30],[40,50,60]])
print("1D array",a1)
print("2D array",a2)

# list vs numpy array
list=[1,2,4]
a3=np.array([1,2,4])
print("list",list*2)
print("array",a3*2) # multiplies each element.


# array creation methods

z=np.zeros(5)
print("zero array",z)

z2=np.zeros((2,3))
print(z2)

o=np.ones(5)
print(o)

o2=np.ones((2,3))
print(o2)

f=np.full(5,7) #size,value u want
print(f)
f2=np.full((2,3),9)
print(f2)


r=np.arange(1,10) #start - stop
print(r)
r2=np.arange(1,20,2) # start - stop - step
print(r2)
r3=np.arange(10,2,-1)
print(r3)

# gives evenly spaced numbers between start and stop
l=np.linspace(1,10,5) # start stop num
print(l)

# random num from start to stop
i=np.random.randint(1,10,size=5)
print(i)

# Properties

a=np.array([10,20,30,90,70,70])
print(a.shape) # num of rows and cols
print(a.size) # num of elements
print(a.ndim) 
print(a.dtype)

# reshape array
print(a.reshape((3,2)))

#transpose
print(a2.T)
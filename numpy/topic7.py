import numpy as np

a=np.array([10,30,20,40,5])
b = np.array([[30, 10, 20],
              [60, 40, 50]])

print(np.sort(a))
print(np.sort(a)[::-1])

print(np.sort(b)) # row wise
print(np.sort(b,axis=0)) #col wise

#argsort - gives og indexes of sorted elements
print(np.argsort(a))
print(np.max(a))
print(np.min(a))
print(np.max(b,axis=1)) #row wise max
print(np.min(b,axis=0)) #col wise

print(np.argmax(a)) #index of max
print(np.argmin(a)) # index of min

print(np.unique(a)) # find unique elements
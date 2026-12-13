import numpy as np

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
c=np.concatenate((a,b))
print(c)

d=np.stack((a,b),axis=1) #col wise
print(d)

e=np.vstack((a,b)) #row wise
print(e)
f=np.hstack((a,b)) #col wise
print(f)

g=np.array([10,20,30,40,50,40])
print(np.split(g,3))
print(np.append(g,80))
print(np.insert(g,2,100))
print(np.delete(g,0))
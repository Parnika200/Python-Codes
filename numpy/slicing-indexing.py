import numpy as np

a=np.array([10,20,30,40])
print(a[0])
print(a[-1])
print(a[1:3])
print(a[2:])
print(a[:2])


a2 = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])

print(a2[0][0])
print(a2[2][2])
print(a2[:,1]) #access column


#boolean indexing - condition
print(a[a>30])
print(a[a%2==0])

print(a2[:,0])
print(a2[0,:])
import numpy as np

a=np.array([10,20,40,50,60,80])
b = np.array([2, 4, 5,5,6,9])

c = np.array([[10, 20, 30],
              [40, 50, 60]])

print(a+5)
print(a-3)
print(a*5)
print(a**2)

print(a+b)
print(a-b)

print(np.sum(a))
print(np.sum(c,axis=1))
print(np.sum(c,axis=0))

print(np.mean(a))
print(np.mean(c,axis=1))
print(np.mean(c,axis=0))

print(np.median(a))
print(np.median(c,axis=1))

# std tells us how far/close values are from avg. 
print(np.std(a))

print(np.cumsum(a)) #running total
print(np.cumprod(a)) #running multi


A = np.array([[1, 2],
              [3, 4]])

B = np.array([[2, 3],
              [4, 5]])

print(A*B) #element wise
print(A@B) #matrix multi (multiply every row with every col)

print(np.sqrt(a))
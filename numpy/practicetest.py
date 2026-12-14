import numpy as np

#Create a NumPy array containing numbers from 10 to 50 with a step of 10.

a=np.arange(10,51,10)
print(a)

#Create a 3 × 3 array of zeros.

z=np.zeros((3,3))
print(z)
#Create a 3 × 3 identity matrix.

e=np.eye(3,3)
print(e)
#Display the dimensions, shape, size and datatype of the first array.
print(a.ndim," ",a.shape," ",a.size)

#Convert the first array into a float array.
b=a.astype(float)
print(b)


a2 = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

"""
1. Display the second row.
2. Display the third column.
3. Display the first two rows and first three columns.
4. Display all elements greater than 60.
5. Extract elements at positions [0, 0] and [2, 3].
"""
print(a2[1,:])
print(a2[:,2])
print(a2[0:1,0:2])
print(a2[a2>60])
print(a2[[0,0],[2,3]])


"""
1. Convert it into a 3 × 4 matrix.
2. Convert it into a 2 × 2 × 3 array.
3. Flatten the array.
4. Find its transpose after converting it into a 3 × 4 matrix.
5. Split the original array into 3 equal parts.
"""
print("slicing")
a3 = np.arange(1, 13)
b=a3.reshape((3,4))
print(a3.reshape((3,4)))
print(a3.reshape((2,2,3)))
print(b.T)
print(np.split(a3,3))

"""
1. Concatenate both arrays.
2. Stack them vertically.
3. Stack them horizontally.
4. Insert 25 at index 2 in a.
5. Delete the element at index 1 from b.
"""
print("\nquestion 5")
a4 = np.array([10, 20, 30])
b2 = np.array([40, 50, 60])
h=np.concatenate((a4,b2))
print(h)
print(np.hstack((a4,b2)))
print(np.vstack((a4,b2)))
np.insert(a4,2,25)
np.delete(b2,1)

print("\nsorting")
print(np.sort(a4))
print(np.sort(a4,descending=True))
print(np.max(a4),np.min(a4))


"""
1. Calculate the total marks.
2. Calculate the average.
3. Find the median.
4. Find the standard deviation.
5. Calculate cumulative sum.
6. Calculate the square root of every element.
"""
marks = np.array([20,70, 80, 90, 60, 100])
print(np.sum(marks))
print(np.average(marks))
print(np.median(marks))
print(np.std(marks))
print(np.cumsum(marks))
print(np.sqrt(marks))

print(np.where(marks<30,0,marks))
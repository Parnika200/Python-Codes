import numpy as np

a=np.array([[10,20,30],
            [40,50,60]])

print(a[:,0]) #access 1 col
print(a[:,2])
print(a[0,:]) #access rows
print(a[1,:])

#fancy indexing
b=np.array([10,20,30,90])
print(b[[0,2]]) #10,30

#exctract elements >30
print(b[b>30])
#even numbers
print(b[b%2==0])

"""
A teacher stores marks of 6 students in a NumPy array:
 [45, 78, 32, 90, 56, 25]. Write a program to extract 
 all students who scored more than 50, calculate how many 
 passed (marks >= 40), and display the highest mark
"""
marks=np.array([45, 78, 32, 90, 56, 25])
print("more than 50",marks[marks>50])
print("passed students",marks[marks>40].size)
print("highest marks",np.max(marks))

"""
Given a 4 × 4 matrix containing numbers from 1 to 16, extract the 
second row, third column, and the bottom-right 2 × 2 submatrix.
"""
a=np.arange(1,17).reshape(4,4)
print(a)
print(a[1,:])
print(a[:,2])

"""
Given an array of integers from 1 to 20, separate all even and odd numbers
 into two different arrays. Display both arrays and their counts.
"""
e=np.arange(1,21)
print(e[e%2==0])
print(e[e%2!=0])

"""
A company stores employee salaries as 
[15000, 25000, 18000, 40000, 12000]. 
Increase salaries below 20000 to 22000 using np.where(). Display the updated salaries.
Show solution
"""
sal=np.array([15000, 25000, 18000, 40000, 12000])
u=np.where(sal<20000,22000,sal)
print(u)

"""
Given a 4 × 4 matrix containing numbers
 from 1 to 16, extract its first row, last row, first column and last column.
"""
j=np.arange(1,17).reshape(4,4)
print(j)
print(j[0,:])
print(j[3,:])
print(j[:,0])
print(j[:,3])

s=np.array([10, 25, 40, 55, 70, 85, 100])
filter=s[(s<30) | (s>70)]
n=np.where(filter>70,0,filter)
print(filter)
print(n)
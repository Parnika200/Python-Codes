import numpy as np

marks = np.array([
    [78, 85, 90],
    [45, 55, 60],
    [90, 95, 92],
    [35, 40, 30],
    [65, 70, 75]
])

"""
1. Display the marks of the third student.
2. Calculate the total marks obtained by each student.
3. Calculate the average marks of each student.
4. Find the average marks in each subject.
5. Identify students who scored an average of at least 60.
6. Find the highest mark in the entire dataset.
7. Replace all marks below 40 with 40.
8. Sort each student's marks in ascending order.
"""
print("marks of 3 student",marks[2,:])
print("student wise marks",np.sum(marks,axis=1))
print("avg of each std",np.average(marks,axis=1))
print("avg of sub",np.average(marks,axis=0))
avg=np.average(marks,axis=0)
print("students who scored avg of 60",avg[avg>=60])
print("max marks",np.max(marks))
print("replace marks",np.where(marks<40,40,marks))
print("sorted",np.sort(marks,axis=1))

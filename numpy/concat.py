import numpy as np

a=np.array([10,20,30])
b=np.arange(1,10)
c=np.concatenate((a,b))
print(c)

d=np.array([[10,20,30],[10,20,30]])
row=np.array([0,0,0])
new_row=np.vstack((d,row)) #add new row
print(new_row)
col=np.array([[0],[0],[0]])
new_col=np.hstack((d,col)) # add new col
print(new_col)

deleted=np.delete(a,0)
print(deleted)
import numpy as np 
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.linalg.inv(a) #inverse of a matrix
print(b)
print()
c = np.transpose(a) #transpose of a matrix
print(c)
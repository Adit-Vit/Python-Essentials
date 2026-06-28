import numpy as np 
a = np.array([1,2,3,4,5])
b = np.array([6,7,8,9,10])
v = np.vstack((a,b))
print(v)
h = np.hstack((a,b))
print(h)
import numpy as np 
a = np.array([[1,2,3],[4,5,6]])
b = np.array([[7,8,9],[10,11,12]])
s = np.add(a,b)
print(s)

# addition using for loops

import numpy as np
a1 = np.array([[1,2,3],[4,5,6]])
b1 = np.array([[7,8,9],[10,11,12]])
result = np.array([[0,0,0],[0,0,0]])
print()
for i in range(len(a1)):
    for j in range(len(a1[0])):
        result[i][j] = a1[i][j] + b1[i][j]
print(result)
print(len(a1)) #number of rows
print(len(a1[0])) #number of columns
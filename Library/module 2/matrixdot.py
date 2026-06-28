import numpy as np 
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[9,8,7],[6,5,4],[3,2,1]])
m = np.dot(a,b)
print(m)


# multiplication using for loops

import numpy as np 
a1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
b1 = np.array([[9,8,7],[6,5,4],[3,2,1]])
result = np.array([[0,0,0],[0,0,0],[0,0,0]])
print()
for i in range(len(a1)):
    for j in range(len(a1[0])):
        for k in range(len(b1)):
            result[i][j] += a1[i][k] * b1[k][j]
print(result)
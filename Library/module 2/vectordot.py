import numpy as np 
list1 = [1,2,3]
a = np.array(list1)
list2 = [5,6,7]
b = np.array(list2)
#c = np.cross(a,b)      alternative method to find cross product
c = np.cross(a,b)
#d = a.dot(b)           alternative method to find dot product
d = np.dot(a,b)     #dot product is different from cross product
print(f"cross product = {c} and dot product = {d}")
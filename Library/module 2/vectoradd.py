#import matplotlib.pyplot as plt
#import numpy as np
#a = np.array([1,2,3,4,5])
#b = np.array([6,7,8,9,10])      alternative method to add and subtract vectors
#v = a + b
#d = b - a
#print(f"addition = {v} and subtraction = {d}")

import matplotlib.pyplot as plt
import numpy as np
list1 = [1,2,3,4]
list2 = [5,6,7,8]
a = np.array(list1)
b = np.array(list2)
s = np.add(a,b)
d = np.subtract(b,a)
print(f"addition = {s} and subtraction = {d}")
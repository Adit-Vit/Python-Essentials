import matplotlib.pyplot as py 
import numpy as np
y = [1,2,3,4]
x = [4,3,2,1]

abc = ["One","Two","Three","Four"]

py.bar(np.arange(len(y))+0.2,y,tick_label = abc , width = 0.2)
py.bar(np.arange(len(x))-0.2,x,tick_label = abc , width = 0.2)

py.title("Bar graph")
py.xlabel("X-axis")
py.ylabel("Y-axis")
py.show()
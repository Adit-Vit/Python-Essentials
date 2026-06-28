import numpy as np
import matplotlib.pyplot as plt
import math 
mass = 10
g = 9.8
height = 20
tmax = (2*height/g)**0.5
print("Time taken by the object to fall = ",tmax)

#Divide the time into 0.01 bins
tarr = np.arange(0,tmax,0.01)
harr = height - 0.5*(g*tarr*tarr)
plt.plot(tarr,harr)
plt.show()
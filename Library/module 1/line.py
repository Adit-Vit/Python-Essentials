import matplotlib.pyplot as plt 
x = [1,2,3,4,5]
y=[1,2,3,4,5]
plt.plot(x,y,label = "Line 1")

x1 = [1,2,3,4,5]
y1 = [5,4,3,2,1]
plt.plot(x1,y1,label = "Line 2")
 
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Plotting lines")
plt.legend()
plt.show()

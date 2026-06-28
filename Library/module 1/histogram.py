import matplotlib.pyplot as py
marks = [10,20,30,4,0,40,50,60,70,80,90,1,2,3,4,5,6,7,8,9]
range = (0,100)
b = 7
py.hist(marks , b , range)


py.xlabel("X-axis")
py.ylabel("Y-axis")
py.show()
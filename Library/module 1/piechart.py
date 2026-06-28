import matplotlib.pyplot as py
subject = ["maths" ,"physics" ,"Computer" , "English" ]
marks = [5,10,11,7]
colors = ['r' , 'g' , 'b' , 'y']
py.pie(marks , labels = subject , colors=colors , autopct="%1.02f%%")
py.show()
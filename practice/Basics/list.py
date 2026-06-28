
# these are lists they are like array
marks = [95 , 85, 76, "Maths"]
marks.append(100)   # append will add the value at the end of the list
marks.insert(0, 99) # insert will add the value at the specified index
marks.remove(76) # remove will remove the specified value from the list
print(marks)

# index number can be negative like -1 
# for negative index number counting will start from behind

arr = [98 , 90 ,80 ,]
print(len(arr)) # it shows length
print(arr[-1])#it will print 80 (-2 will print 90)


ar = [99 , 97 , 89]
print(ar[0:2])#it will print 99, 97
#print(ar[1:]) it will print 97, 89


ab = [1, 2, 3, 4, 5]

i=0
while i < len(ab):
    print(ab[i] , end=" ")
    i = i+1 

ab.clear() # it will clear the list

print(ab)
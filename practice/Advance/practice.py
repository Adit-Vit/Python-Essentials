# to find the digits of a number
number = int(input("Enter a number : "))
di = list(str(number)) #['1', '2', '3', '4', '5']
x = [int(i) for i in di]# [1, 2, 3, 4, 5]
print(x)
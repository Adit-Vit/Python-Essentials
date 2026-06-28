# to find the digits of a number
number = int(input("Enter a number : "))
di = list(str(number)) #['1', '2', '3', '4', '5']
di = [int(i) for i in str(number)]# [1, 2, 3, 4, 5]

# to find the length of the digits
x = len(di)
t = []# to store the power of each digit

# to find the sum of the power of each digit
def k():
    for j in range(len(di)):
        t.append(di[j]**x)
        total_sum = 0
# to find the sum of the power of each digit
    for b in t:
     total_sum += b
    print(total_sum)
# to check whether the number is armstrong or not
    if total_sum == number:
        print(f"{number} is an Armstrong number")
    else:
        print(f"{number} is not an Armstrong number")
k()
# Program to check if a number is palindrome or not

num = int(input("Enter a number: "))
temp = num  # store original number
rev = 0     # to store reversed number

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print(temp, "is a palindrome number")
else:
    print(temp, "is not a palindrome number")
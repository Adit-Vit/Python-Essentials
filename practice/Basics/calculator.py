a = input("Enter 1st number")
b = input("Enter 2nd number")
operator = input("Enter operator +,-,*,/")

if operator == "+":
    result = int(a) + int(b)

elif operator == "-":
    result = int(a) - int(b)

elif operator == "*":
    result = int(a) * int(b)

elif operator == "/":
    result = int(a) / int(b)

else:
    result = "Invalid operator"

print("The result is " + str(result))
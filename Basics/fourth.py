a = input("Enter a number: ")
b = input("Enter another number: ")
c = input("Enter one more number: ")
d = input("Enter the operator")
e = input("Enter the 2nd operator")
if d == "+" and e == "+":
    print(int(a) + int(b) + int(c))
elif d == "+" and e == "-":
    print(int(a) + int(b) - int(c))
elif d == "+" and e == "*":
    print(int(a) + int(b) * int(c))
elif d == "+" and e == "/":
    print(int(a) + int(b) / int(c))
elif d == "+" and e == "%":
    print(int(a) + int(b) % int(c))
elif d == "+" and e == "**":
    print(int(a) + int(b) ** int(c))
elif d == "+" and e == "//":
    print(int(a) + int(b) // int(c))   

elif d == "-" and e == "+":
    print(int(a) - int(b) + int(c))
elif d == "-" and e == "-":
    print(int(a) - int(b) - int(c))
elif d == "-" and e == "*":             
    print(int(a) - int(b) * int(c))
elif d == "-" and e == "/":
    print(int(a) - int(b) / int(c))
elif d == "-" and e == "%":
    print(int(a) - int(b) % int(c))
elif d == "-" and e == "**":
    print(int(a) - int(b) ** int(c))
elif d == "-" and e == "//":
    print(int(a) - int(b) // int(c))  

elif d == "*" and e == "+":
    print(int(a) * int(b) + int(c))
elif d == "*" and e == "-":        
    print(int(a) * int(b) - int(c))
elif d == "*" and e == "*":
    print(int(a) * int(b) * int(c))
elif d == "*" and e == "/":
    print(int(a) * int(b) / int(c))
elif d == "*" and e == "%":
    print(int(a) * int(b) % int(c))
elif d == "*" and e == "**":
    print(int(a) * int(b) ** int(c))
elif d == "*" and e == "//":
    print(int(a) * int(b) // int(c))  

elif d == "/" and e == "+":
    print(int(a) / int(b) + int(c))
elif d == "/" and e == "-":
    print(int(a) / int(b) - int(c))
elif d == "/" and e == "*":
    print(int(a) / int(b) * int(c))
elif d == "/" and e == "/":
    print(int(a) / int(b) / int(c)) 
elif d == "/" and e == "%":
    print(int(a) / int(b) % int(c))
elif d == "/" and e == "**":
    print(int(a) / int(b) ** int(c))
elif d == "/" and e == "//":
    print(int(a) / int(b) // int(c))  

elif d == "//" and e == "+":
    print(int(a) // int(b) + int(c))
elif d == "//" and e == "-":
    print(int(a) // int(b) - int(c))
elif d == "//" and e == "*":
    print(int(a) // int(b) * int(c))
elif d == "//" and e == "/":
    print(int(a) // int(b) / int(c)) 
elif d == "//" and e == "%":
    print(int(a) // int(b) % int(c))
elif d == "//" and e == "**":
    print(int(a) // int(b) ** int(c))
elif d == "//" and e == "//":
    print(int(a) // int(b) // int(c))

elif d == "**" and e == "+":
    print(int(a) ** int(b) + int(c))
elif d == "**" and e == "-":        
    print(int(a) ** int(b) - int(c))
elif d == "**" and e == "*":
    print(int(a) ** int(b) * int(c))
elif d == "**" and e == "/":
    print(int(a) ** int(b) / int(c))
elif d == "**" and e == "%":
    print(int(a) ** int(b) % int(c))
elif d == "**" and e == "**":
    print(int(a) ** int(b) ** int(c))
elif d == "**" and e == "//":
    print(int(a) ** int(b) // int(c))

elif d == "%" and e == "+":
    print(int(a) % int(b) + int(c))
elif d == "%" and e == "-":        
    print(int(a) % int(b) - int(c))
elif d == "%" and e == "*":
    print(int(a) % int(b) * int(c))
elif d == "%" and e == "/":
    print(int(a) % int(b) / int(c))
elif d == "%" and e == "%":
    print(int(a) % int(b) % int(c))
elif d == "%" and e == "**":
    print(int(a) % int(b) ** int(c))
elif d == "%" and e == "//":
    print(int(a) % int(b) // int(c))        

else:
    print("Invalid operator")
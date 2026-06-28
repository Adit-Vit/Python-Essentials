a = input("Enter your Gender (M/F): ") #to take input(Gender) from the user

b = int(input("Enter your age: ")) #to take input(Age) from the user

c = input("Enter your marital status (Y/N): ") #to take input(Marital status) from the user

if a == 'M' and b<35 or a == 'M' and c=='N':
    print("You are eligible for insurance")
elif a == 'F' and b<30 or a == 'F' and c=='N':
    print("You are eligible for insurance")
else:
    print("You are not eligible for insurance")
    
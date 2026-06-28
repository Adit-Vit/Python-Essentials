def find_gcd_euclidean(a, b):
    while b:
        """The while b: loop in the Euclidean algorithm is the core of an efficient process 
            for finding the greatest common divisor (GCD). The loop's meaning is to repeatedly 
            calculate remainders until one of the numbers becomes zero. At that point, 
            the other number holds the GCD"""
        a, b = b, a % b
    return a

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: ")) 

gcd_value = find_gcd_euclidean(num1, num2)
print(f"The GCD of {num1} and {num2} is: {gcd_value}")

def fibonacci_series(n):
    a,b = 0,1
    for i in range(n):
        print(a , end=" ")
        a ,b=b,a+b  
        """The new value of a becomes the current value of b.
            The new value of b becomes the sum of the old a and old b.
            This calculation generates the next Fibonacci number."""

fibonacci_series(10)        

print()
print(2&2)
print(2|2)
print(2^2)
print(2>>2) 
print(2<<4)
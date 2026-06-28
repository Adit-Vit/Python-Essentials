def sum(n):
    
    if n==0:
        return 0
    
    return sum(n-1) +n 
    
print(sum(10))  
 

 #Recursive function for factorial
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

result = factorial(5)
print(result)

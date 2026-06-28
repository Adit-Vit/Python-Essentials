'''first = input("Enter 1st number")
second = input("Enter 2nd number")

# first and second are string type variable
sum = first + second # no addition happens
print(sum)
print("The sum is " +sum)

# convert string to integer 
sum2 = int(first) + int(second)
print(sum2) # only prints the value

# convert to string then print if sentence is there
print("The sum is " + str(sum2)) 

 
a = 5
b = 10
print(a+b)'''

def small(n):
    i = 2
    while i<=n:
        if n%i==0:
            return i
        i+=1
n = int(input("Enter a number: "))
print(small(n))

def name(n , tolerance=1e-10):
    guess = n/2.0
    while(guess*guess - n )>tolerance:
        next_guess = 0.5 * (guess + n/guess)
        guess = next_guess
    return guess
n = int(input("Enter a number: "))
print(name(n))
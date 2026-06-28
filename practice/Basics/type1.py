# Function definition
def abc_xyz(a,b): #Parameters
    sum = int(a)+int(b)
    print(str(sum))
    return sum

abc_xyz(1,2)    #arguments
abc_xyz(3,4)
abc_xyz(5,6)

def hello_ab():
    print("Hello world")
hello_ab()
hello_ab() # Function calling
hello_ab()    

# finding the average of three numbers
def avg_erg(a , b , c):
    avg = (a+b+c)/3
    print(avg)

avg_erg(3 , 4 , 5)

list = [2,3,4,5,6]
def len_list():
    print( list , end=' ')
    print(len(list))
len_list()    

# function for finding factorial
def fact_real(n):
     fact=1
     for i in range(1,n+1):
       fact = fact*i
     print(fact)
fact_real(5)         




# conversion inr to usd
#1 usd = 82.5 inr
def fun(inr):
    usd = inr/82.5
    print(usd)

fun(1000)    


# function to find odd or even

n = int(input("Enter a number"))
def odd_even():
    if n%2==0:
        print("Even")
    else:
        print("odd")

odd_even()


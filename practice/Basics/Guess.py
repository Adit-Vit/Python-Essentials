import random

def guess(a):
    random_number = random.randint(1 , a) #random.randint generates a random number and (1,a) means the range of the random number
    guess = 0 #doing it so that the number does not be 0
    while guess != random_number:
        guess = int(input(f"Guess the number between 1 to {a} "))
        if guess < random_number: 
            print("Sorry guess is too low try again")

        elif guess>random_number:
            print("sorry guess is too high try again")

    print(f"Congratulation you have guessed the number {random_number} ")




def guess2(x):
    low = 1
    high = x
    feedback =''
    
    while feedback != 'c' and low != high:
        guess = random.randint(low , high)
        feedback = input(f"Is {guess} high [h] or low [l]").lower
        if feedback == 'h' :
            high = guess - 1
        elif feedback == 'l' :
            low = guess + 1    
        
    print(f"Yay!! i have guessed your number {guess}")
    

guess(10)    

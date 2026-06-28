print("Welcome to the Vending Machine!")
print()
coin = input("Enter coins of 1 , 2 , 5 rupee to get a vending machine item: ")
if coin == '5' or coin == '2' or coin == '1':
    print(f"you have put {coin} rupee coin")
    print(f"You got {coin} litre water bottle!")
else:
    print("Invalid coin! Please enter a coin of rupee 1 , 2 and 5.")
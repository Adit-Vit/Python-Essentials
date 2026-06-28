#we will use string concatination
#to create a madlib
#we will use input to get words from the user
#and then we will use string concatination to create a madlib


#types of printing
y=" guruji "
print("Subscribe to "+y)
print("Subscribe to {}".format(y))
print(f"Subscribe to {y}")#it will print the string where you put the brakets
print("Subscribe to %s"%y) #old method of printing


#Madlib starts 

adj = input("Adjective : ")
verb1 = input("Verb1 : ")
verb2 = input("Verb2 : ")
famouse_person = input("Famouse person : ")
madlib = f"Computer programming is so {adj} it make me so excited all the time because \
    Ilove to {verb1}. Stay hydrated and {verb2} like you are {famouse_person}"

print(madlib)
# Object Oriented Programming
class Student:

    name = "Karan"
    age = "20"
   
#s1 is an object of class Student
s1 = Student()
print(s1.name)
print(s1.age)


class car :
   
    def __init__(self , fullname):# init is a constructor 
# self is a reference to the current instance of the class
        #self is used to access variables of this class only
        # in another class we can create another "self" parameter
        self.name = fullname
        print("Constructor called")

c1 = car("Mercedes")   
print(c1.name)  

c2 = car("BMW")
print(c2.name)
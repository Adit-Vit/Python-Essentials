# module functions
# prints all math module functions
import math
print(dir(math))

# prints sqrt of number only
from math import sqrt 
print(sqrt(144))

from math import * # imports all functions

#User defined function

# def + Function_name(variables)
def abc_xyz(a , b):
    print(a**b)

abc_xyz(2, 4)    
# in function name _ is important like abc_xyz

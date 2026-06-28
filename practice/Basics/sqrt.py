# Level 1

"""n = input("Enter a number: ")
if float(n) < 0:
    print("Square root of negative numbers is not defined in the set of real numbers.")
else:
    sqrt_value = float(n) ** 0.5
    print(f"The square root of {n} is: {sqrt_value}")
"""
# Level 2
"""
import math 
n = input("Enter a number: ")
if float(n)<0:
    print("Square root of negative numbers is not defined in the set of real numbers.")
else:
    sqrt_value = math.sqrt(float(n))
    print(f"The square root of {n} is: {sqrt_value}")    

# Level 2
def bmi(wieght , height):
    bmi_value = wieght / (height ** 2)
    return bmi_value
def height_meter(bmi , wieght):
    height_value = (wieght / bmi) ** 0.5
    return height_value

wieght = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi_value = bmi(wieght, height)
print(f"Your BMI is: {bmi_value}")
"""
#level 3
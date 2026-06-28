#level 1 using arithmetic operator
x = 9
y = x ** 0.5
print(f"The square root of {x} is: {y}")    

#level 2  using math module
import math 
x = input("Enter a number: ")
if float(x)<0:
    print("Square root of negative numbers is not defined in the set of real numbers.")
else:       
    y = math.sqrt(float(x))
    print(f"The square root of {x} is: {y}")

#Level 3
import math

# Constants
G = 6.674 * (10 ** -11)       # Gravitational constant in Nm^2/kg^2
M = 5.972 * (10 ** 24)        # Mass of Earth in kg
r = 384400 * 1000             # Distance from Earth to Moon in meters

# Calculate orbital velocity
velocity = math.sqrt(G * M / r)

# Print result
print(f"The Moon's orbital velocity around Earth is approximately {velocity:.2f} m/s")    


# Level 4

import math

def calculate_speed_from_skid_marks(coefficient_of_friction, skid_mark_length):
    """
    Calculates the estimated speed of a car from skid marks using the formula:
    V = sqrt(30 * f * d)

    Args:
        coefficient_of_friction (float): The coefficient of friction between the tires and the road.
        skid_mark_length (float): The length of the skid marks in feet.

    Returns:
        float: The estimated speed of the car in miles per hour (mph).
               Returns None if inputs are invalid (e.g., negative values).
    """
    if coefficient_of_friction < 0 or skid_mark_length < 0:
        print("Error: Coefficient of friction and skid mark length must be non-negative.")
        return None
    
    speed = math.sqrt(30 * coefficient_of_friction * skid_mark_length)
    return speed

if __name__ == "__main__":
    try:
        f = float(input("Enter the coefficient of friction (e.g., 0.7 for dry asphalt): "))
        d = float(input("Enter the length of the skid marks in feet: "))

        estimated_speed = calculate_speed_from_skid_marks(f, d)

        if estimated_speed is not None:
            print(f"\nThe estimated speed of the car was: {estimated_speed:.2f} mph")
    except ValueError:
        print("Error: Invalid input. Please enter numerical values for friction and length.")

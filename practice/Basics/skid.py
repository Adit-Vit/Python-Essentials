
import math


def get_drag_factor():
    print("Select the road surface type:")
    print("1. Dry Asphalt (f = 0.70)")
    print("2. Wet Asphalt (f = 0.50)")
    print("3. Gravel (f = 0.40)")
    print("4. Snow (f = 0.25)")
    print("5. Ice (f = 0.10)")
    print("6. Grass (f = 0.35)")
    print("7. Concrete (f = 0.75)")
    print()
    
    choice = input("Enter the number for the surface type: ")
    
    # Assign drag factor based on choice
    if choice == "1":
        f = 0.70
        surface = "Dry Asphalt"
    elif choice == "2":
        f = 0.50
        surface = "Wet Asphalt"
    elif choice == "3":
        f = 0.40
        surface = "Gravel"
    elif choice == "4":
        f = 0.25
        surface = "Snow"
    elif choice == "5":
        f = 0.10
        surface = "Ice"
    elif choice == "6":
        f = 0.35
        surface = "Grass"
    elif choice == "7":
        f = 0.75
        surface = "Concrete"
    else:
        print("Invalid choice, defaulting to Dry Asphalt.")
        f = 0.70
        surface = "Dry Asphalt"
    
    return f, surface

def calculate_speed(d, f, n):
    # Formula: Speed = sqrt(30 * d * f * n)
    speed = math.sqrt(30 * d * f * n)
    return speed



def main():
    
    # Get user inputs
    try:
        d = float(input("Enter the skid distance (in feet): "))
        f, surface = get_drag_factor()
        n = float(input("Enter the braking efficiency (1 = full braking, e.g. 0.75): "))
    except :
        print("Invalid input! Please enter numeric values.")
        return

    # Calculate speed
    speed_mph = calculate_speed(d, f, n)

    # Display results
    
    print(f"Skid Distance: {d:.2f} feet")
    print(f"Road Surface:  {surface}")
    print(f"Drag Factor (f): {f}")
    print(f"Braking Efficiency (n): {n}")
    print(f"Estimated Speed: {speed_mph:.2f} mph ")
    
    
    # Interpret results
    if speed_mph > 75:
        print(" Warning: The vehicle was likely overspeeding!")
    elif speed_mph < 20:
        print(" The vehicle was moving at a low speed.")
    else:
        print(" The vehicle speed appears to be within a normal range.")
    
    print("Program complete. Drive safe! ")

if __name__ == "__main__":
    main()

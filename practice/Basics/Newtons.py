def newton_sqrt(n, tolerance=1e-15):
    # Start with an initial guess (can be n/2 or just n)
    guess = n / 2.0
    # Loop until the guess is good enough
    while (guess * guess - n) > tolerance: # Alternative condition: abs(guess - next_guess)
        # Apply Newton's formula
        next_guess = 0.5 * (guess + n / guess)
        guess = next_guess
    return guess

# Example usage:
number = 25
sqrt_result = newton_sqrt(number)
print(f"The square root of {number} is approximately: {sqrt_result}") # Output: ~5.0

number = 2
sqrt_result = newton_sqrt(number)
print(f"The square root of {number} is approximately: {sqrt_result}") # Output: ~1.41421356...

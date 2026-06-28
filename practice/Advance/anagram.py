x = input("Enter first string: ")
y = input("Enter second string: ")
   
    # Convert strings to lowercase to handle case-insensitivity
s1_lower = x.lower()
s2_lower = y.lower()

    # Anagrams must have the same length
if len(s1_lower) != len(s2_lower):
        print("The strings are not anagrams (different lengths).")
elif sorted(s1_lower) == sorted(s2_lower):
    print("The strings are anagrams.")
         


def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # return index if found
    return -1  # return -1 if not found

# Example usage
numbers= eval(input("Enter a list: "))
print(numbers)
key = int(input("Enter the number to search for : "))
result = linear_search(numbers, key)

if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
             #Using split() for space-separated input

#user_list = input("Enter items separated by space: ").split()
#print(user_list)

           #Using map() for space-separated integers input

#numbers = list(map(int, input("Enter numbers separated by space: ").split()))
#print(numbers)

                      #Using eval() for list input

#user_list = eval(input("Enter a list: "))
#print(user_list)


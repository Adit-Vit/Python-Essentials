def insertion(arr):
   
    n = len(arr)
    # Traverse through 1 to len(arr)
    for i in range(1, n):
        key = arr[i]  
        j = i - 1     

        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Example usage:
my_list = [12, 11, 13, 5, 6]
sorted_list = insertion(my_list)
print(f"Sorted list: {sorted_list}")

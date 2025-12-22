def insertion_sort(arr):
    # Loop through the array starting from the second element
    for i in range(1, len(arr)):
        key = arr[i]      # The element to be placed correctly
        j = i - 1

        # Move elements that are greater than key
        # one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Place key in its correct position
        arr[j + 1] = key

# Example usage
numbers = [8, 3, 5, 2, 9]
insertion_sort(numbers)
print(numbers)
# Output: [2, 3, 5, 8, 9]
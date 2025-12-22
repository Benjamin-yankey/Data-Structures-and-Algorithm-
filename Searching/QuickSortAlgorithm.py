def quick_sort(arr):
    # Base case: if the array has 0 or 1 element, it is already sorted
    if len(arr) <= 1:
        return arr

    # Choose the pivot (here, the middle element)
    pivot = arr[len(arr) // 2]

    # Elements smaller than the pivot
    left = [x for x in arr if x < pivot]

    # Elements equal to the pivot
    middle = [x for x in arr if x == pivot]

    # Elements greater than the pivot
    right = [x for x in arr if x > pivot]

    # Recursively sort left and right parts and combine them
    return quick_sort(left) + middle + quick_sort(right)


# Example usage
numbers = [10, 7, 8, 9, 1, 5,7]
sorted_numbers = quick_sort(numbers)
print(sorted_numbers)
# Output: [1, 5, 7, 7, 8, 9, 10]
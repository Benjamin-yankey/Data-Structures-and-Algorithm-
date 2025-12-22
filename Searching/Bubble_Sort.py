def bubble_sort(arr):
    n = len(arr)

    # Outer loop for number of passes
    for i in range(n):
        swapped = False

        # Inner loop for comparisons
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # If no swaps occurred, array is already sorted
        if not swapped:
            break

# Example
numbers = [5, 3, 8, 4, 2]
bubble_sort(numbers)
print(numbers)

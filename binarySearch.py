def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        # Find the middle position
        mid = low + (high - low) // 2
        
        if arr[mid] == target:
            return True  # Found the target
        
        elif arr[mid] < target:
            # Target is bigger → go right
            low = mid + 1
        
        else:  # arr[mid] > target
            # Target is smaller → go left
            high = mid - 1

    return False  # Target not in list

arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = 23

if binary_search(arr, target):
    print("Found!")
else:
    print("Not found.")

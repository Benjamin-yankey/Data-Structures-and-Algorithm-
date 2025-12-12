def rotate_array_extra_space(nums, k):
    """
    Rotate array to the right by k steps using O(n) extra space.
    
    Method: Create a new array where each element at index i
    goes to position (i + k) % n in the new array.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums (list[int]): Input array
        k (int): Number of steps to rotate
    """
    if not nums or k == 0:
        return
    
    n = len(nums)
    k = k % n  # Handle k larger than array length
    
    if k == 0:
        return
    
    # Create temporary array
    temp = [0] * n
    
    # Fill temp array with rotated elements
    for i in range(n):
        temp[(i + k) % n] = nums[i]
    
    # Copy back to original array
    for i in range(n):
        nums[i] = temp[i]


def rotate_array_reverse(nums, k):
    """
    Rotate array in-place using the reverse method with O(1) extra space.
    
    Three-step process:
    1. Reverse entire array
    2. Reverse first k elements
    3. Reverse remaining n-k elements
    
    Example for nums = [1,2,3,4,5,6,7], k = 3:
    1. Reverse entire: [7,6,5,4,3,2,1]
    2. Reverse first 3: [5,6,7,4,3,2,1]
    3. Reverse last 4: [5,6,7,1,2,3,4]
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums or k == 0:
        return
    
    n = len(nums)
    k = k % n
    
    if k == 0:
        return
    
    def reverse(arr, left, right):
        """Reverse array between indices left and right (inclusive)."""
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
    
    # Step 1: Reverse entire array
    reverse(nums, 0, n - 1)
    
    # Step 2: Reverse first k elements
    reverse(nums, 0, k - 1)
    
    # Step 3: Reverse remaining elements
    reverse(nums, k, n - 1)


def rotate_array_cyclic(nums, k):
    """
    Rotate array in-place using cyclic replacements.
    
    Method: Move each element directly to its final position,
    saving the displaced element and continuing the cycle.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums or k == 0:
        return
    
    n = len(nums)
    k = k % n
    
    if k == 0:
        return
    
    # Count number of elements moved
    count = 0
    
    for start in range(n):
        if count >= n:
            break
            
        current = start
        prev_value = nums[start]
        
        while True:
            # Calculate next position
            next_idx = (current + k) % n
            # Save value at next position
            temp = nums[next_idx]
            # Put previous value in next position
            nums[next_idx] = prev_value
            # Update for next iteration
            prev_value = temp
            current = next_idx
            count += 1
            
            # If we're back to start, break the cycle
            if current == start:
                break


def test_rotate_array():
    """Test function for array rotation methods."""
    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]),
        ([-1, -100, 3, 99], 2, [3, 99, -1, -100]),
        ([1, 2, 3, 4, 5], 0, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5, 6], 4, [3, 4, 5, 6, 1, 2]),
        ([1], 10, [1]),
    ]
    
    print("Testing Array Rotation:")
    print("=" * 60)
    
    # Test method 1: Extra space
    print("\nMethod 1: Using O(n) extra space")
    for i, (nums, k, expected) in enumerate(test_cases):
        test_nums = nums.copy()
        rotate_array_extra_space(test_nums, k)
        if test_nums == expected:
            print(f"Test {i+1}: PASSED")
        else:
            print(f"Test {i+1}: FAILED")
            print(f"  Input: {nums}, k={k}")
            print(f"  Expected: {expected}")
            print(f"  Got: {test_nums}")
    
    # Test method 2: Reverse method (in-place)
    print("\nMethod 2: Reverse method (in-place, O(1) space)")
    for i, (nums, k, expected) in enumerate(test_cases):
        test_nums = nums.copy()
        rotate_array_reverse(test_nums, k)
        if test_nums == expected:
            print(f"Test {i+1}: PASSED")
        else:
            print(f"Test {i+1}: FAILED")
            print(f"  Input: {nums}, k={k}")
            print(f"  Expected: {expected}")
            print(f"  Got: {test_nums}")
    
    # Test method 3: Cyclic replacement (in-place)
    print("\nMethod 3: Cyclic replacement (in-place, O(1) space)")
    for i, (nums, k, expected) in enumerate(test_cases):
        test_nums = nums.copy()
        rotate_array_cyclic(test_nums, k)
        if test_nums == expected:
            print(f"Test {i+1}: PASSED")
        else:
            print(f"Test {i+1}: FAILED")
            print(f"  Input: {nums}, k={k}")
            print(f"  Expected: {expected}")
            print(f"  Got: {test_nums}")
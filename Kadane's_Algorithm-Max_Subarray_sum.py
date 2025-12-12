def max_subarray_sum(nums):
    """
    Find the maximum sum of any contiguous subarray using Kadane's Algorithm.
    
    Kadane's Algorithm works by iterating through the array and at each position,
    deciding whether to:
    1. Start a new subarray at the current element, or
    2. Extend the previous subarray by adding the current element
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Args:
        nums (list[int]): Input array of integers
        
    Returns:
        int: Maximum sum of any contiguous subarray
    """
    if not nums:
        return 0
    
    # Initialize with first element
    current_max = nums[0]
    global_max = nums[0]
    
    # Track indices for the maximum subarray (optional but useful)
    start_idx = 0
    end_idx = 0
    temp_start = 0
    
    for i in range(1, len(nums)):
        # Kadane's Algorithm core logic:
        # Either start a new subarray at nums[i], or extend the previous subarray
        if nums[i] > current_max + nums[i]:
            # Start new subarray at nums[i]
            current_max = nums[i]
            temp_start = i
        else:
            # Extend previous subarray
            current_max = current_max + nums[i]
        
        # Update global maximum if current_max is larger
        if current_max > global_max:
            global_max = current_max
            start_idx = temp_start
            end_idx = i
    
    # Return both max sum and the subarray indices (optional)
    # return global_max, nums[start_idx:end_idx + 1]
    return global_max


def max_subarray_sum_with_subarray(nums):
    """
    Enhanced version that also returns the actual subarray.
    
    Args:
        nums (list[int]): Input array
        
    Returns:
        tuple: (max_sum, subarray_start_index, subarray_end_index)
    """
    if not nums:
        return 0, -1, -1
    
    current_max = nums[0]
    global_max = nums[0]
    
    # Track the start and end indices of current and global max subarrays
    current_start = 0
    global_start = 0
    global_end = 0
    
    for i in range(1, len(nums)):
        # Decide whether to extend current subarray or start new one
        if nums[i] > current_max + nums[i]:
            current_max = nums[i]
            current_start = i
        else:
            current_max = current_max + nums[i]
        
        # Update global maximum
        if current_max > global_max:
            global_max = current_max
            global_start = current_start
            global_end = i
    
    return global_max, global_start, global_end


def test_max_subarray():
    """Test function for Kadane's Algorithm."""
    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),  # [4, -1, 2, 1]
        ([1, 2, 3, 4, 5], 15),                  # [1, 2, 3, 4, 5]
        ([-1, -2, -3, -4], -1),                 # [-1] (single element)
        ([1, -2, 3, -1, 2, -4, 5, -3, 2], 7),   # [5, -3, 2]? Actually [3, -1, 2, -4, 5, -3, 2]
        ([0, 0, 0, 0], 0),
        ([5, 4, -1, 7, 8], 23),                 # [5, 4, -1, 7, 8]
    ]
    
    print("Testing Maximum Subarray Sum (Kadane's Algorithm):")
    print("=" * 60)
    
    all_passed = True
    for i, (nums, expected) in enumerate(test_cases):
        result = max_subarray_sum(nums)
        if result == expected:
            print(f"Test {i+1}: PASSED - Max sum = {result}")
        else:
            print(f"Test {i+1}: FAILED - Expected {expected}, Got {result}")
            all_passed = False
    
    print()
    
    # Test with subarray tracking
    print("Testing with subarray tracking:")
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_sum, start, end = max_subarray_sum_with_subarray(nums)
    print(f"Array: {nums}")
    print(f"Maximum sum: {max_sum}")
    print(f"Maximum subarray: {nums[start:end+1]}")
    print(f"Indices: [{start}, {end}]")
    
    return all_passed
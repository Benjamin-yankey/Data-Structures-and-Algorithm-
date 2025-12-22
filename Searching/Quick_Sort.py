import random

def quickselect(nums, k):
    """
    Returns the k-th smallest element (1-indexed)
    """
    pivot = random.choice(nums)
    
    lows = [x for x in nums if x < pivot]
    highs = [x for x in nums if x > pivot]
    pivots = [x for x in nums if x == pivot]

    if k <= len(lows):
        return quickselect(lows, k)
    elif k <= len(lows) + len(pivots):
        return pivot
    else:
        return quickselect(highs, k - len(lows) - len(pivots))


def minimum_subarray_sum_difference(nums, k):
    # Step 1: Find pivot
    P = quickselect(nums, k)

    # Step 2: Partition
    less = [x for x in nums if x < P]
    greater = [x for x in nums if x > P]
    pivots = [x for x in nums if x == P]

    sum_less = sum(less)
    sum_greater = sum(greater)
    pivot_sum = sum(pivots)

    # Step 3: Assign pivot(s)
    if sum_greater > sum_less:
        sum_greater += pivot_sum
    else:
        sum_less += pivot_sum

    # Step 4: Return absolute difference
    return abs(sum_less - sum_greater)

nums = [8, 3, 1, 5, 2]
k = 3


result = minimum_subarray_sum_difference(nums, k)
print("Minimum Subarray Sum Difference:", result)
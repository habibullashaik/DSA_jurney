def sorted_two_sum(arr, target):
    # Start with the smallest and largest elements.
    # Since the array is sorted, these two pointers allow us
    # to adjust the sum efficiently without checking every pair.
    left = 0
    right = len(arr) - 1

    # Continue until the pointers meet.
    # We stop when left == right because we cannot use
    # the same element twice.
    while left < right:

        # Calculate the current pair's sum.
        current_sum = arr[left] + arr[right]

        # 🎯 Found the required pair.
        if current_sum == target:
            # Return 1-based indices as required.
            return [left + 1, right + 1]

        # Current sum is too small.
        # Since the array is sorted:
        # - Moving the right pointer left would make the sum even smaller.
        # - So the ONLY way to increase the sum is to move the left pointer.
        elif current_sum < target:
            left += 1

        # Current sum is too large.
        # Since the array is sorted:
        # - Moving the left pointer right would make the sum even larger.
        # - So the ONLY way to decrease the sum is to move the right pointer.
        else:
            right -= 1

    # No valid pair found.
    # (This line is rarely reached if the problem guarantees one solution.)
    return -1